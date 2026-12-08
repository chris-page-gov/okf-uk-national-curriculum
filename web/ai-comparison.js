const byId = id => document.getElementById(id);
function element(tag, text) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  return node;
}
function link(label, url) {
  const a = element('a', label);
  a.href = url;
  return a;
}
function list(items, render) {
  const ul = element('ul');
  for (const item of items) {
    const li = element('li');
    li.append(...render(item));
    ul.append(li);
  }
  return ul;
}
const view = byId('view');
const filters = {
  mappings: ['subject', 'stage', 'domain', 'status', 'classification', 'endpoint'],
  ledger: ['subject', 'stage', 'status', 'audit_status', 'interpretation', 'intent', 'signals'],
  partitions: ['subject', 'stage'],
};
const titles = {stage:'Key stage', status:'Curriculum status', subject:'Subject', domain:'Competency domain',
  classification:'Alignment', endpoint:'Either endpoint', audit_status:'Review status', signals:'Screening signal',
  intent:'Learning intent', interpretation:'Interpretation'};
const pageSize = 10;
let offset = 0;
let data;
function items() {
  if (view.value === 'coverage') return Object.entries(data.mapping_coverage).map(([id, row]) => ({id, ...row}));
  if (view.value === 'partitions') return data.coverage.by_subject_stage;
  return data[view.value];
}
function values(row, field) {
  return field === 'endpoint' ? [row.source, row.target] : [row[field] ?? []].flat();
}
function route(kind, fields = {}) {
  const url = new URL(location.href);
  url.search = new URLSearchParams({view:kind, ...fields});
  return url.href;
}
function graphLink(id) {
  const url = new URL(byId('explorer-link').href);
  url.hash = 'records/' + id + '.md';
  return url.href;
}
function competency(item, row) {
  const details = element('details');
  details.append(element('summary', item.label),
    element('p', [item.progression, item.locator].filter(Boolean).join(' · ')));
  if (item.objective) details.append(element('p', item.objective_reference + ' · ' + item.objective));
  if (item.learning_activity) details.append(element('p', 'Activity · ' + item.learning_activity));
  for (const [level, expectation] of Object.entries(item.learner_expectations ?? {})) {
    details.append(element('p', level + ' · ' + expectation));
  }
  for (const [name, field] of [['Assessment','assessment_example'], ['Classroom example','learning_scenario']]) {
    if (item[field]) details.append(element('p', name + ' · ' + item[field].summary + ' · ' + item[field].locator));
  }
  if (item.skills) {
    details.append(element('p','Skills · ' + item.skills.join(', ')), element('p','Attitudes · ' + item.attitudes.join(', ')),
      list(row.knowledge_statements.filter(k => item.knowledge_codes.includes(k.code)), k => [k.code + ' · ' + k.summary]));
  }
  details.append(link('Find mappings involving this competency', route('mappings',{endpoint:item.id})));
  return details;
}
function detail(row) {
  switch (view.value) {
    case 'mappings': {
      const start = data.nodes[row.source], end = data.nodes[row.target];
      const graph = element('div');
      graph.className = 'comparison-edge';
      graph.append(link(start.label, route('mappings',{endpoint:row.source})),
        element('span', '→ ' + row.classification.replaceAll('-', ' ') + ' →'),
        link(end.label, route('mappings',{endpoint:row.target})));
      return [graph, element('p',row.rationale),
        list(row.sources, s => [link(s.locator, s.url), ' · ' + s.edition]),
        link('Trace this mapping in OKF Explorer',graphLink(row.id))];
    }
    case 'ledger':
      return [link(row.label, row.source),
        element('p', [...row.subject, ...row.stage, ...row.status, row.audit_status, ...row.signals].join(' · ')),
        ...(row.description || []).map(t => element('p',t)),
        ...(row.rationale ? [element('p',row.interpretation + ' · ' + row.rationale)] : [])];
    case 'progression':
      return [element('h2',row.group.stage.join(', ')), link(row.group.label, row.group.source),
        list(row.statements,item => [link(item.label,item.source), ' · ' + item.status.join(', '),
          list([...item.examples, ...item.guidance],child => [link(child.description[0] || child.label, child.source), ' · ' + child.status.join(', ')])])];
    case 'frameworks': {
      const source = data.sources.find(s => s.id === row.source);
      const counts = data.framework_counts[row.source];
      return [element('h2',source.title + ' · ' + source.edition), element('p',source.publisher + ' · ' + counts.count
        + ' published competencies · ' + counts.locally_identified + ' individually recorded'),
        link('Published framework',source.url), ' · ', link('Source licence',source.licence),
        element('p',source.rights_note || source.attribution || source.access || ''),
        ...(row.assessment_guidance ? [element('p',row.assessment_guidance)] : []),
        list(row.domains,domain => [element('strong',domain.title),list(domain.competencies,c => [competency(c,row)])])];
    }
    case 'partitions':
      return [element('h2',row.subject + ' · ' + row.stage),
        element('p',row.records + ' inventory records · ' + row.explicit_ai_candidates + ' lexical AI candidates · '
          + row.source_checked + ' source-checked · ' + row.contextual_reviews + ' in the contextual sample'),
        link('Inspect this part of the audit',route('ledger',{subject:row.subject,stage:row.stage}))];
    case 'coverage': {
      const source = data.sources.find(s => s.id === row.id);
      return [element('h2',source.title + ' · ' + source.edition),
        element('p',row.covered_competencies + ' of ' + row.denominator + ' published competencies have an incident mapping of any classification.'),
        element('p',row.source_as_subject + ' appear as the source and ' + row.source_as_object + ' as the target. '
          + row.not_individually_ingested + ' are outside the local item register.'),
        ...(row.unmapped.length ? [element('p','Individually recorded competencies awaiting a mapping'),
          list(row.unmapped,id => [data.nodes[id].label])] : [])];
    }
    case 'proposals':
      return [element('h2',row.stage + ' · ' + row.title),element('p',row.author + ' · ' + row.status), element('p',row.objective),element('p',row.activity),
        list(row.assessment,rule => [rule]),element('p',row.safeguards),
        list(row.related_mappings,id => [link('Trace mapping · ' + id,graphLink(id))]),
        list(row.evidence,id => [link(data.nodes[id].label,data.nodes[id].source)])];
    case 'gaps':
      return [element('h2',row.question),element('p',row.status + ' · ' + row.scope),element('p',row.finding),element('p',row.needed),link('Inspect the evidence',graphLink(row.id))];
    case 'timeline':
      return [element('h2',row.date + ' · ' + row.label),element('p',row.status),link('Source',row.source),' · ',link('Explore the connected records',graphLink(row.id))];
    case 'scenarios':
      return [element('h2',row.label),element('p','Assumption · ' + row.assumption),element('p',row.recommendation),
        list(row.evidence,id => [link(data.nodes[id].label,data.nodes[id].source)])];
    case 'recommendations':
      return [element('h2',row.label),link('Trace the proposal and its evidence',graphLink(row.id))];
    default:
      return [element('h2',row.title),element('p',row.method),element('p',row.finding),element('p',row.limitations),
        link(row.publisher + ' · ' + row.date,row.url)];
  }
}
function render(updateUrl = true) {
  const selections = [...byId('filters').querySelectorAll('select')].filter(s => s.value);
  const rows = items().filter(row => selections.every(s => values(row,s.name).includes(s.value)));
  offset = Math.min(offset, Math.max(0, Math.floor((rows.length - 1) / pageSize) * pageSize));
  if (updateUrl) {
    const params = Object.fromEntries(selections.map(s => [s.name,s.value]));
    if (offset) params.page = 1 + offset / pageSize;
    history.replaceState(null,'',route(view.value,params));
  }
  byId('counts').textContent = rows.length ? (offset+1) + '–' + Math.min(offset+pageSize,rows.length) + ' of ' + rows.length : 'No entries match the selected facets.';
  byId('results').replaceChildren(...rows.slice(offset,offset+pageSize).map(row => {
    const li = element('li'); li.append(...detail(row)); return li;
  }));
  byId('previous').disabled = !offset;
  byId('next').disabled = offset+pageSize >= rows.length;
}
function reset(params = new URLSearchParams()) {
  byId('filters').replaceChildren(...(filters[view.value] ?? []).map(field => {
    const label = element('label',titles[field] + ' ');
    const select = element('select'); select.name = field;
    const choices = [...new Set(items().flatMap(row => values(row,field)))].sort();
    select.append(new Option('Any',''),...choices.map(v => new Option(field === 'endpoint' ? data.nodes[v].label : v,v)));
    if (choices.includes(params.get(field))) select.value = params.get(field);
    select.addEventListener('change',() => { offset=0; render(); });
    label.append(select); return label;
  }));
  const page = Number(params.get('page') || 1);
  offset = Number.isSafeInteger(page) && page > 0 ? (page-1)*pageSize : 0;
  render();
}
try {
  const response = await fetch('data/ai-comparison.json');
  if (!response.ok) throw new Error('Comparison evidence could not be loaded.');
  data = await response.json();
  view.addEventListener('change',() => reset());
  byId('previous').addEventListener('click',() => { offset -= pageSize; render(); });
  byId('next').addEventListener('click',() => { offset += pageSize; render(); });
  const params = new URL(location.href).searchParams;
  if ([...view.options].some(o => o.value === params.get('view'))) view.value = params.get('view');
  reset(params);
  byId('comparison').hidden=false; byId('load').hidden=true;
} catch (error) {
  byId('load').textContent=error.message;
}
