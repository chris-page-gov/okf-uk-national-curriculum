const find = id => document.getElementById(id);
const facets = {subject: 'Subject', stage: 'Key stage', year: 'Year group', type: 'Record type', status: 'Source status', tier: 'Pupil tier'};
const pageSize = 24;
let index, byId, predicates, manifest, token = 0;
const cache = new Map();
function el(tag, text, cls) {
  const item = document.createElement(tag);
  if (text !== undefined) item.textContent = text;
  if (cls) item.className = cls;
  return item;
}
function link(text, href) {
  const a = el('a', text); a.href = href; return a;
}
function human(text) { return text.replace(/([a-z])([A-Z])/g, '$1 $2'); }
function options(row, facet) { return facet === 'type' ? row[6] : row[3][facet] || ['Unspecified']; }
function address(params) { return location.pathname + (params.size ? '?' + params.toString() : ''); }
function recordLink(id) {
  const p = new URLSearchParams(location.search);
  for (const key of ['predicate','other','direction']) p.delete(key);
  p.set('id', id);
  return link(byId.get(id)?.[1] || id, address(p));
}
async function getJson(path, expected) {
  const response = await fetch(path);
  if (!response.ok) throw Error('Could not load ' + path);
  const bytes = await response.arrayBuffer();
  if (expected) {
    const hash = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', bytes)), n => n.toString(16).padStart(2,'0')).join('');
    if (hash !== expected) throw Error('Checksum mismatch for ' + path);
  }
  if(path.endsWith('.gz')){
    const inflated = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
    return new Response(inflated).json();
  }
  return JSON.parse(new TextDecoder().decode(bytes));
}
function buildFilters() {
  for (const [key, name] of Object.entries(facets)) {
    const values = [...new Set(index.flatMap(row => options(row,key)))].sort((a,b)=>a.localeCompare(b,'en-GB',{numeric:true}));
    const box = el('details'); box.open = key === 'subject' || key === 'stage';
    box.append(el('summary',name));
    const group = el('fieldset'); group.setAttribute('aria-label',name);
    for (const value of values) {
      const label = el('label'), input = el('input');
      input.type='checkbox'; input.name=key; input.value=value;
      label.append(input,document.createTextNode(human(value)));group.append(label);
    }
    box.append(group);find('dimensions').append(box);
  }
}
function change(params, replace = false) {
  history[replace?'replaceState':'pushState'](null,'',address(params));render().catch(fail);
}
function submitFilters(replace) {
  const p = new URLSearchParams(new FormData(find('filters'))); if (!p.get('q')) p.delete('q');
  change(p, replace);
}
function button(text, action) {
  const b = el('button',text);b.type='button';b.addEventListener('click',action);return b;
}
function family(row) { return [human(row[2]), ...(row[3].subject||[]), ...(row[3].stage||[])].join(' · '); }
function section(parent, title) { parent.append(el('h3',title)); }
async function boundFile(path) {
  if(!cache.has(path))cache.set(path,getJson(path,manifest.sha256[path]));
  return cache.get(path);
}
async function showEvidence(parent,row,record,params) {
  const direction=params.get('direction'), pred=params.get('predicate'), other=params.get('other');
  if(!pred || !['in','out'].includes(direction) || !record[direction].some(([p,id])=>p===pred && id===other))return;
  const targetRow=byId.get(other);
  const neighbour=(await boundFile('data/records/'+targetRow[4]+'.json'))[other];
  const start=direction==='out'?record:neighbour, end=direction==='out'?neighbour:record;
  const shard=direction==='out'?row[4]:targetRow[4];
  const graph=await boundFile('data/linked/'+shard+'.jsonld.gz');
  const a=graph['@graph'].find(n=>n.source===start.iri && n.target===end.iri && n.predicate===predicates[pred].iri);
  if(!a)throw Error('The selected statement has no qualified evidence.');
  const box=el('section',undefined,'facts');box.id='assertion';
  box.append(el('h3','Relationship evidence'),el('p',start.title+' → '+a.label+' → '+end.title),
    el('p',a.authority.label),el('code',a.predicate));
  for(const proof of a.evidence){
    const cite=el('p');cite.append(link('Open the cited Turtle statement',proof.url),' · ',el('code',proof.source_sha256));box.append(cite);
  }
  box.append(el('p',a.rights.assertion),el('p','Assertion IRI'),el('code',a['@id']));
  parent.append(box);
}
function renderRelations(item, pairs, incoming, currentId) {
  if (!pairs.length) return;
  const box=el('details'); box.open = pairs.length <= 20;
  box.append(el('summary',(incoming?'Incoming':'Outgoing') + ' relationships (' + pairs.length + ')'));
  const list=el('ul');
  let shown=0;
  function more() {
    const until=Math.min(shown+75,pairs.length);
    for (;shown<until;shown++) {
      const [p,id]=pairs[shown]; const names=predicates[p];
      const li=el('li');li.append((incoming?names?.inverse:names?.label)||p,' · ',recordLink(id));
      const route=new URLSearchParams(location.search);route.set('id',currentId);
      route.set('direction',incoming?'in':'out');route.set('predicate',p);route.set('other',id);
      const proof=link('Evidence',address(route));proof.setAttribute('aria-label','Evidence for '+(names?.label||p)+' and '+byId.get(id)[1]);
      li.append(' · ',proof);list.append(li);
    }
    if (shown===pairs.length) load.remove();
  }
  const load=button('Show more links',more);box.append(list,load);more();item.append(box);
}
async function detail(row, ticket) {
  const path='data/records/'+row[4]+'.json';
  const r=(await boundFile(path))[row[0]];
  if (ticket!==token) return;
  const wrap=el('article',undefined,'record');
  const p=new URLSearchParams(location.search);for(const key of ['id','predicate','other','direction'])p.delete(key);
  wrap.append(link('← Back to results',address(p)),el('p',family(row),'kind'),el('h2',r.title));
  const facts=el('div',undefined,'facts');
  facts.append(el('strong','England · 2028 consultation draft'),el('p','This record reproduces source edition 0.1.0. Subject, stage and year filters follow published placements where available.'));
  for (const source of r.source) {
    const para=el('p');para.append(link('Inspect the source statement ↗',source.resource));facts.append(para);
  }
  wrap.append(facts);
  await showEvidence(wrap,row,r,new URLSearchParams(location.search));
  if(ticket!==token)return;
  const d=el('dl');
  for (const [name,values] of Object.entries(r.fields)) {
    for (const v of values) {
      if (!('@value' in v)) continue;
      const local=name.split(/[/#]/).pop();
      const dd=el('dd',v['@value']);if(v['@language'])dd.lang=v['@language'];
      d.append(el('dt',human(local)+(v['@language']?' ('+v['@language']+')':'')),dd);
    }
  }
  section(wrap,'Source wording');wrap.append(d);
  renderRelations(wrap,r.out,false,row[0]);renderRelations(wrap,r.in,true,row[0]);
  const info=el('details');info.append(el('summary','Identifiers and downloads'));
  const code=el('code',r.iri);info.append(code,el('p','The publisher uses this IRI as an identifier during consultation.'));
  info.append(link('Markdown record','bundle/records/'+row[0]+'.md'),' · ',link('YAML-LD shard','data/linked/'+row[4]+'.yamlld.gz'),' · ',link('JSON-LD shard','data/linked/'+row[4]+'.jsonld.gz'));
  for(const source of r.source){const para=el('p',undefined,'small');para.append('Source SHA-256 ',el('code',source['x-sha256']));info.append(para);}
  wrap.append(info);find('detail').replaceChildren(wrap);find('message').textContent='Record detail';
}
async function render() {
  const ticket=++token,p=new URLSearchParams(location.search),q=p.get('q')||'';
  const graphParams = new URLSearchParams({scope:'all',predicate:''});
  for (const key of ['q', ...Object.keys(facets)]) for (const value of p.getAll(key)) graphParams.append(key, value);
  find('filteredGraph').href = 'walkthroughs.html?' + graphParams;
  find('filteredGraph').hidden = p.has('id');
  find('query').value=q;
  for (const input of document.querySelectorAll('input[type=checkbox]')) {
    input.checked=p.getAll(input.name).includes(input.value);
    if(input.checked)input.closest('details').open=true;
  }
  for(const id of ['detail','matches','pager'])find(id).replaceChildren();
  if(p.has('id')) {
    const row=byId.get(p.get('id'));
    if (!row) { find('message').textContent='No record has this identifier in the pinned edition.';return; }
    return detail(row,ticket);
  }
  const terms=q.toLocaleLowerCase('en-GB').trim().split(/\s+/).filter(Boolean);
  const active=Object.keys(facets).filter(k=>p.has(k));
  const matches=index.filter(row=>{
    const text=[row[0],row[1],row[5],family(row)].join(' ').toLocaleLowerCase('en-GB');
    return terms.every(t=>text.includes(t)) && active.every(k=>p.getAll(k).some(v=>options(row,k).includes(v)));
  });
  const pages=Math.ceil(matches.length/pageSize);
  const page=Math.max(1,Math.min(Number.parseInt(p.get('page')||'1',10)||1,pages));
  find('message').textContent=matches.length ? matches.length.toLocaleString('en-GB')+' records · page '+page+' of '+pages : 'No matching records. Try clearing a filter or using fewer words.';
  for(const row of matches.slice((page-1)*pageSize,page*pageSize)) {
    const item=el('article',undefined,'row');item.append(el('div',family(row),'kind'),recordLink(row[0]));if(row[5])item.append(el('p',row[5].length>175?row[5].slice(0,174)+'…':row[5],'small'));find('matches').append(item);
  }
  function turn(n){p.set('page',n);change(p);find('results').focus();}
  if(page>1)find('pager').append(button('Previous records',()=>turn(page-1)));
  if(page<pages)find('pager').append(button('Next records',()=>turn(page+1)));
}
function fail(error){find('message').textContent='The edition could not be loaded. '+error.message;}
async function start(){
  manifest=await getJson('data/manifest.json');
  [index,predicates]=await Promise.all(['data/search.json','data/predicates.json'].map(path=>getJson(path,manifest.sha256[path])));
  byId=new Map(index.map(r=>[r[0],r]));index.sort((a,b)=>a[1].localeCompare(b[1],'en-GB')||a[0].localeCompare(b[0]));
  buildFilters();await render();
  find('filters').addEventListener('submit',e=>{e.preventDefault();submitFilters(false);});
  find('query').addEventListener('input',()=>submitFilters(true));
  find('dimensions').addEventListener('change',()=>submitFilters(false));
  find('filters').addEventListener('reset',e=>{e.preventDefault();change(new URLSearchParams());});
  window.addEventListener('popstate',()=>render().catch(fail));
  document.addEventListener('click',e=>{
    const a=e.target.closest('a');if(!a||e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
    const url=new URL(a.href);if(url.origin===location.origin&&url.pathname===location.pathname&&!url.hash){
      e.preventDefault();change(url.searchParams);find('results').focus();
    }
  });
}
start().catch(fail);
