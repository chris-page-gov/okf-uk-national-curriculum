const byId = id => document.getElementById(id);
const create = (tag, text) => {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  return node;
};
function citation(label, href) {
  const link = create('a', label);
  link.href = href;
  return link;
}
function list(items, render) {
  const result = create('ul');
  for (const item of items) {
    const row = create('li');
    row.append(...render(item));
    result.append(row);
  }
  return result;
}
const filters = {
  mappings: ['subject', 'stage', 'domain', 'status', 'classification'],
  ledger: ['subject', 'stage', 'status', 'audit_status', 'signals'],
};
const titles = {
  stage: 'Key stage', status: 'Draft status', audit_status: 'Review status',
  signals: 'Screening signal', subject: 'Subject', domain: 'Competency domain',
  classification: 'Alignment',
};
const pageSize = 10;
const view = byId('view');
let offset = 0;
let data;
function values(row, field) {
  return [row[field] ?? []].flat();
}
function detail(row) {
  if (view.value === 'mappings') {
    const start = data.nodes[row.source];
    const end = data.nodes[row.target];
    return [
      create('h2', start.label + ' → ' + end.label),
      create('p', row.classification.replaceAll('-', ' ') + ' · ' + row.rationale),
      list(row.sources, (source) => [
        citation(source.locator, source.url), ' · ' + source.edition,
      ]),
    ];
  }
  if (view.value === 'ledger') {
    return [citation(row.label, row.source),
      create('p', [...row.subject, ...row.stage, ...row.status, row.audit_status, ...row.signals].join(' · '))];
  }
  if (view.value === 'progression') {
    return [create('h2', row.group.stage.join(', ')), citation(row.group.label, row.group.source),
      list(row.statements, (item) => [
        citation(item.label, item.source), ' · ' + item.status.join(', '),
        list([...item.examples, ...item.guidance], (support) => [
          citation(support.description[0] || support.label, support.source), ' · ' + support.status.join(', '),
        ]),
      ])];
  }
  if (view.value === 'frameworks') {
    const source = data.sources.find(item => item.id === row.source);
    const count = data.framework_counts[row.source].count;
    return [create('h2', source.title + ' · ' + source.edition),
      create('p', source.publisher + ' · ' + (count ?? 'Metadata only') + (count === null ? '' : ' competencies')),
      citation('Published framework', source.url), ' · ', citation('Licence', source.licence),
      list(row.domains, domain => [create('strong', domain.title), list(domain.competencies, competency =>
        [competency.label + ' · ' + competency.locator])])];
  }
  if (view.value === 'proposals') {
    return [create('h2', row.stage + ' · ' + row.title), create('p', row.objective), create('p', row.activity),
      list(row.assessment, rule => [rule]), create('p', row.safeguards),
      list(row.evidence, id => [citation(data.nodes[id].label, data.nodes[id].source)])];
  }
  return [create('h2', row.title), create('p', row.method), create('p', row.finding),
    create('p', row.limitations), citation(row.publisher + ' · ' + row.date, row.url)];
}
function render() {
  const rows = data[view.value].filter(row => [...byId('filters').querySelectorAll('select')]
    .every(select => !select.value || values(row, select.name).includes(select.value)));
  byId('counts').textContent = rows.length
    ? (offset + 1) + '–' + Math.min(offset + pageSize, rows.length) + ' of ' + rows.length
    : 'No entries match the selected facets.';
  byId('results').replaceChildren(...rows.slice(offset, offset + pageSize).map(row => {
    const entry = create('li');
    entry.append(...detail(row));
    return entry;
  }));
  byId('previous').disabled = offset === 0;
  byId('next').disabled = offset + pageSize >= rows.length;
}
function reset() {
  byId('filters').replaceChildren(...(filters[view.value] ?? []).map(field => {
    const label = create('label', titles[field] + ' ');
    const select = create('select');
    select.name = field;
    const selections = [...new Set(data[view.value].flatMap(row => values(row, field)))].sort();
    select.append(new Option('Any', ''), ...selections.map(value => new Option(value, value)));
    select.addEventListener('change', () => { offset = 0; render(); });
    label.append(select, ' ');
    return label;
  }));
  offset = 0;
  render();
}
try {
  const response = await fetch('data/ai-comparison.json');
  if (!response.ok) throw new Error('Comparison evidence could not be loaded.');
  data = await response.json();
  view.addEventListener('change', reset);
  byId('previous').addEventListener('click', () => { offset -= pageSize; render(); });
  byId('next').addEventListener('click', () => { offset += pageSize; render(); });
  reset();
  byId('comparison').hidden = false;
  byId('load').hidden = true;
} catch (error) {
  byId('load').textContent = error.message;
}
