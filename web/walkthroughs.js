import {facetNames, facet, human, recordFilter} from './record-filters.js';
const byId = id => document.getElementById(id);
const facetKeys = Object.keys(facetNames);
const pageSize = 5;
let catalogue, records, graph, predicates, indices, comparisons;
const evaluationBase = 'https://github.com/chris-page-gov/okf-uk-national-curriculum/blob/main/evaluation/';
const element = (tag, text) => {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  return node;
};
const link = (label, href) => Object.assign(element('a', label), {href});
const option = (value, text) => new Option(text, value);
const sourceBase = () => 'https://github.com/chris-page-gov/national-curriculum-dataset/blob/' + catalogue.source_revision + '/';
const recordURL = slug => './?' + new URLSearchParams({id: slug});
const english = new Intl.Collator('en-GB', {numeric: true});
const count = value => value.toLocaleString('en-GB');

async function load(path, sha) {
  const response = await fetch(path);
  if (!response.ok) throw Error('Could not open ' + path);
  const bytes = await response.arrayBuffer();
  if (sha) {
    const hash = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', bytes)), byte => byte.toString(16).padStart(2, '0')).join('');
    if (hash !== sha) throw Error('The edition checksum changed for ' + path);
  }
  if (path.endsWith('.gz')) return new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).json();
  return JSON.parse(new TextDecoder().decode(bytes));
}

function navigate(params) {
  const url = new URL(location.href);
  url.search = params.toString();
  history.pushState(null, '', url);
  render();
}

function selectCase(id) {
  navigate(new URLSearchParams({case: id}));
}

function fillChoice(id, options, selected) {
  const select = byId(id);
  select.replaceChildren(...options);
  select.value = selected;
}

function addStep(title, text, action, target) {
  const li = element('li');
  li.append(element('strong', title), element('p', text), link(action, target));
  byId('steps').append(li);
}

function drawComparison(item) {
  const review = comparisons[item.id];
  byId('model-review').hidden = !review;
  const collections = [
    [byId('blind-attempts'), review?.blind_attempts],
    [byId('hosted-attempts'), review?.hosted_attempts],
    [byId('attempts'), review?.attempts],
  ];
  for (const [container] of collections) container.replaceChildren();
  byId('hosted-review').hidden = !review?.hosted_attempts;
  if (!review) return;
  const hasBlind = Boolean(review.blind_attempts);
  byId('blind-review').hidden = !hasBlind;
  byId('historical-recommendation').hidden = !hasBlind;
  byId('historical-attempts').open = !hasBlind;
  byId('comparison').href = evaluationBase + 'case-comparisons.md#' + item.id.toLowerCase();
  byId('recommendation').textContent = review.blind_recommendation ?? review.recommendation;
  byId('historical-recommendation').replaceChildren(
    element('p', review.recommendation),
    link('Historical recommendation record', evaluationBase + review.recommendation_record)
  );
  const evidence = byId('recommendation-evidence');
  evidence.replaceChildren(link('Recommendation record', evaluationBase + (review.blind_recommendation_record ?? review.recommendation_record)));
  item.sources.forEach((path, i) => evidence.append(' · ', link('Curriculum source ' + (i + 1), sourceBase() + path)));
  if (review.hosted_attempts) {
    byId('hosted-recommendation').textContent = review.hosted_recommendation;
    const report = link('Read the hosted comparison for this question', evaluationBase + 'hosted/comparison.md#' + item.id.toLowerCase());
    report.id = 'hosted-comparison';
    byId('hosted-evidence').replaceChildren(
      link('Hosted recommendation record', evaluationBase + review.hosted_recommendation_record),
      ' · ', report
    );
  }
  const maximum = 2 * item.weights.reduce((sum, value) => sum + value, 0);
  for (const [container, attempts] of collections) {
    container.append(...(attempts ?? []).map(attempt => attemptCard(attempt, item, review, maximum)));
  }
}

function attemptCard(attempt, item, review, maximum) {
  const article = element('article');
  if (attempt.model_key) article.dataset.model = attempt.model_key;
  const details = element('details');
  const answer = element('p', attempt.answer);
  answer.className = 'recorded-answer';
  const criteria = element('ol');
  const notes = attempt.criterion_notes ??
    (attempt.marks === review.recommendation_record ? review.criterion_notes : []);
  item.criteria.forEach((criterion, i) => {
    const line = element('li', criterion + ' · ' + attempt.scores[i] + '/2, weight ' + item.weights[i]);
    if (notes[i]) line.append(element('p', notes[i]));
    criteria.append(line);
  });
  details.append(element('summary', 'Read the recorded answer and criterion marks'), answer, criteria);
  if (attempt.recommendation) {
    const note = element('p', attempt.recommendation);
    note.className = 'attempt-recommendation';
    details.append(note);
  }
  details.append(link('Observed answer', evaluationBase + attempt.run), ' · ', link('Marking record', evaluationBase + attempt.marks));
  if (attempt.source_links?.length) {
    const sources = element('ul');
    sources.className = 'recorded-source-links';
    sources.setAttribute('aria-label', 'Links from the recorded answer');
    for (const {label, url} of attempt.source_links) {
      const item = element('li');
      item.append(link(label, url));
      sources.append(item);
    }
    details.append(sources);
  }
  article.append(element('h5', attempt.title), element('p', 'Score ' + attempt.scores.reduce((sum, value) => sum + value, 0) + '/6 · Weighted score ' + attempt.weighted + '/' + maximum));
  if (attempt.flags.length) {
    const flags = element('ul');
    flags.append(...attempt.flags.map(flag => element('li', flag)));
    article.append(element('p', 'Critical checks flagged by the reviewer'), flags);
  } else {
    article.append(element('p', 'The reviewer flagged no critical checks.'));
  }
  article.append(details);
  return article;
}

function drawStory(item) {
  byId('kind').textContent = item.persona + ' · ' + human(item.kind);
  byId('heading').textContent = item.question;
  byId('story').textContent = item.story;
  byId('steps').replaceChildren();
  addStep(item.milestones[0].when, item.milestones[0].action, 'Open the worked record', recordURL(item.anchor));
  addStep('Follow the relationship', item.read, 'Inspect the directed links', '#graph');
  addStep('Check the edition', item.sources[0].split('#')[0], 'Inspect the publisher’s evidence', sourceBase() + item.sources[0]);
  addStep(item.milestones[1].when, item.milestones[1].action, 'Read the worked answer', '#worked');
  byId('graphIntro').textContent = item.read;
  byId('answer').textContent = item.answer;
  // These links describe our teaching activity. Curriculum assertions are rendered separately.
  const tree = element('ul');
  tree.className = 'evidence-tree';
  const root = element('li', item.persona), stories = element('ul'), story = element('li', item.story);
  const questions = element('ul'), question = element('li', item.question), branches = element('ul');
  for (const [label, href] of [
    ['Worked record · ' + records[indices.get(item.anchor)][1], recordURL(item.anchor)],
    ...item.sources.map(path => ['Cited source · ' + path, sourceBase() + path]),
    ['Marking criteria', '#criteria'],
  ]) {
    const branch = element('li');
    branch.append(link(label, href));
    branches.append(branch);
  }
  question.append(branches); questions.append(question); story.append(questions);
  stories.append(story); root.append(stories); tree.append(root);
  byId('argument').replaceChildren(tree);
  const sources = byId('sources');
  sources.replaceChildren();
  for (const path of item.sources) {
    const li = element('li');
    li.append(link(path, sourceBase() + path));
    sources.append(li);
  }
  byId('criteria').replaceChildren(...item.criteria.map((value, index) => element('li', value + ' · up to ' + (2 * item.weights[index]) + ' points')));
  drawComparison(item);
  byId('taskLink').href = 'evaluation.html?' + new URLSearchParams({case: item.id});
}

function endpoint(index) {
  const [id, label, kind] = records[index];
  const node = element('span');
  node.className = 'node';
  const focus = new URLSearchParams(location.search);
  focus.set('focus', id); focus.set('scope', 'focus'); focus.set('predicate', ''); focus.delete('page');
  const pivot = link('Explore its neighbours', 'walkthroughs.html?' + focus + '#graph');
  pivot.className = 'pivot';
  pivot.setAttribute('aria-label', 'Explore its neighbours · ' + label);
  node.append(element('small', human(kind)), link(label, recordURL(id)), pivot);
  return node;
}

function drawTriple([source, property, target]) {
  const predicate = graph.predicates[property];
  const row = element('li'), flow = element('div'), rel = element('span', predicates[predicate].label);
  flow.className = 'graph-endpoints';
  rel.className = 'relation';
  flow.append(endpoint(source), rel, endpoint(target));
  const params = new URLSearchParams({id: records[source][0], direction: 'out', predicate, other: records[target][0]});
  const proof = link('Inspect this assertion and its source', './?' + params + '#assertion');
  proof.className = 'proof';
  row.append(flow, proof);
  return row;
}

function drawGraph(item, params) {
  const scope = params.get('scope') === 'all' ? 'all' : 'focus';
  const focus = indices.has(params.get('focus')) ? params.get('focus') : item.anchor;
  const anchor = indices.get(focus);
  byId('focusLine').replaceChildren();
  if (scope === 'focus') byId('focusLine').append('Focus record · ', link(records[anchor][1], recordURL(focus)));
  const edges = scope === 'all' ? graph.edges : graph.edges.filter(([s, , t]) => s === anchor || t === anchor);
  const available = new Set(edges.map(edge => graph.predicates[edge[1]]));
  const chosen = params.has('predicate') ? params.get('predicate') : item.predicate;
  const predicate = available.has(chosen) ? chosen : '';
  fillChoice('predicate', [option('', 'All relationships'), ...[...available].sort().map(key => option(key, predicates[key].label))], predicate);
  byId('scope').value = scope;
  const rule = ['source','target','both','either'].includes(params.get('edgeRule')) ? params.get('edgeRule') : 'either';
  byId('edgeRule').value = rule;
  const filters = new Map();
  for (const key of facetKeys) {
    const values = new Set(params.getAll(key));
    const group = byId(key);
    for (const input of group.querySelectorAll('input')) input.checked = values.has(input.value);
    if (values.size) { filters.set(key, values); group.open = true; }
    group.querySelector('summary').textContent = facetNames[key] + (values.size ? ' (' + values.size + ')' : '');
  }
  const words = (params.get('q') || '').trim().toLocaleLowerCase('en-GB').split(/\s+/).filter(Boolean);
  byId('q').value = params.get('q') || '';
  if (filters.size || words.length) byId('more').open = true;
  const match = filters.size || words.length ? records.map(recordFilter(params)) : null;
  const selected = edges.filter(([s,p,t]) => {
    if (predicate && graph.predicates[p] !== predicate) return false;
    if (!match) return true;
    if (rule === 'source') return match[s];
    if (rule === 'target') return match[t];
    return rule === 'both' ? match[s] && match[t] : match[s] || match[t];
  });
  const pages = Math.ceil(selected.length / pageSize);
  const number = Math.max(1, Math.min(Number.parseInt(params.get('page'), 10) || 1, pages));
  const shown = selected.slice((number - 1) * pageSize, number * pageSize);
  byId('count').textContent = selected.length ? count(selected.length) + ' ' + (selected.length === 1 ? 'relationship' : 'relationships') + ' · page ' + count(number) + ' of ' + count(pages) : 'No relationships match these filters.';
  byId('links').replaceChildren(...shown.map(drawTriple));
  const pager = byId('pages');
  pager.replaceChildren();
  for (const [label, next] of [['Previous', number - 1], ['Next', number + 1]]) {
    if (next < 1 || next > pages) continue;
    const button = element('button', label);
    button.type = 'button';
    button.addEventListener('click', () => {params.set('page', next); navigate(params); byId('count').focus();});
    pager.append(button);
  }
}

function render() {
  const params = new URLSearchParams(location.search);
  const atlasView = params.get('view') === 'atlas';
  document.body.classList.toggle('atlas-view', atlasView);
  byId('page-title').textContent = atlasView ? 'Explore the filtered curriculum' : 'Question walkthroughs';
  byId('page-intro').textContent = atlasView ? 'Follow the source and target of each matching assertion. Share or bookmark this address to reopen the same view.' : 'Choose a task, follow its evidence and explore the relationships behind the answer.';
  const item = params.has('case') ? catalogue.cases.find(c => c.id === params.get('case')) : catalogue.cases[0];
  if (!item) {
    byId('guide').hidden = true;
    byId('load').replaceChildren('Unknown question. ',link('Open the first walkthrough','walkthroughs.html'));
    byId('load').hidden = false;
    return;
  }
  byId('load').hidden = true;
  byId('guide').hidden = false;
  byId('role').value = item.persona;
  fillChoice('case', catalogue.cases.filter(c => c.persona === item.persona).map(c => option(c.id, human(c.kind) + ' · ' + c.question)), item.id);
  drawStory(item);
  drawGraph(item, params);
  if (atlasView) {byId('graphIntro').textContent = ''; byId('resetGraph').textContent = 'Clear filters';}
  else byId('resetGraph').textContent = 'Restore worked view';
}

async function start() {
  catalogue = await load('data/walkthroughs.json');
  [records, graph, predicates, comparisons] = await Promise.all([load('data/search.json', catalogue.search_sha256), load(catalogue.edges, catalogue.sha256), load('data/predicates.json'), load('data/walkthrough-comparisons.json')]);
  indices = new Map(records.map((r, i) => [r[0], i]));
  const roles = [...new Set(catalogue.cases.map(c => c.persona))].sort(english.compare);
  fillChoice('role', roles.map(r => option(r, r)), roles[0]);
  for (const key of facetKeys) {
    const values = [...new Set(records.flatMap(row => facet(row, key)))].sort(english.compare);
    const group = element('details');
    group.id = key;
    group.append(element('summary', facetNames[key]));
    const box = element('fieldset');
    box.setAttribute('aria-label', facetNames[key]);
    for (const value of values) {
      const label = element('label');
      const input = element('input');
      Object.assign(input, {type: 'checkbox', name: key, value});
      label.append(input, document.createTextNode(human(value)));
      box.append(label);
    }
    group.append(box);
    byId('dimensions').append(group);
  }
  byId('role').addEventListener('change', e => selectCase(catalogue.cases.find(c => c.persona === e.target.value).id));
  byId('case').addEventListener('change', e => selectCase(e.target.value));
  byId('graph-filters').addEventListener('submit', event => event.preventDefault());
  byId('graph-filters').addEventListener('change', e => {
    const params = new URLSearchParams(location.search);
    params.set('case', byId('case').value);
    if (e.target.type === 'checkbox') {
      params.delete(e.target.name);
      for (const input of byId(e.target.name).querySelectorAll('input:checked')) params.append(input.name, input.value);
    } else params.set(e.target.id, e.target.value);
    if (e.target.id === 'scope') params.set('predicate', '');
    params.delete('page');
    navigate(params);
  });
  byId('resetGraph').addEventListener('click', () => {
    byId('more').open = false;
    for (const key of facetKeys) byId(key).open = false;
    if (new URLSearchParams(location.search).get('view') === 'atlas') navigate(new URLSearchParams({view:'atlas',scope:'all',predicate:''}));
    else selectCase(byId('case').value);
  });
  byId('links').addEventListener('click', event => {
    const pivot = event.target.closest('a.pivot');
    if (!pivot || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    navigate(new URL(pivot.href).searchParams);
    byId('graph-heading').tabIndex = -1; byId('graph-heading').focus();
  });
  byId('count').tabIndex = -1;
  window.addEventListener('popstate', render);
  render();
  if (location.hash === '#hosted-review' && byId('hosted-review').offsetParent) {
    byId('hosted-review').scrollIntoView();
  }
}
start().catch(error => {byId('load').hidden = false; byId('load').textContent = error.message;});
