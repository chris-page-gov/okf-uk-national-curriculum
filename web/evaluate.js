const byId = id => document.getElementById(id);
const select = byId('persona');
const caseChoice = byId('case-choice');
let cases, current, started, finished, runId;
function option(value,text) {return new Option(text,value);}
function pick(items) {
  const value = new Uint32Array(1);
  crypto.getRandomValues(value);
  return items[Math.floor(value[0] / 2**32 * items.length)];
}
function scores() {
  return [...document.querySelectorAll('#criteria select')].map(s => s.value === '' ? null : Number(s.value));
}
function update() {
  const marks = scores();
  const awarded = marks.reduce((sum,value,i)=>sum+(value||0)*current.weights[i],0);
  const max = 2*current.weights.reduce((a,b)=>a+b,0);
  byId('total').textContent = awarded+' of '+max+' weighted marks';
  byId('export').disabled = marks.includes(null);
  return {scores:marks,weighted_score:awarded,weighted_max:max,max_score:2*marks.length};
}
function openMark() {
  if (!byId('answer').value.trim()) {byId('notice').textContent='Enter an answer before marking.';return;}
  finished = new Date().toISOString();
  byId('answer').readOnly=true;
  byId('finish').disabled=true;
  byId('notice').textContent='';
  byId('criteria').replaceChildren();
  current.expected.forEach((criterion,i)=>{
    const label=document.createElement('label');
    const field=document.createElement('select');
    field.append(option('','Choose marks'),option('0','0'),option('1','1'),option('2','2'));
    field.addEventListener('change',update);
    label.append(document.createTextNode(criterion+' (weight '+current.weights[i]+') '),field);
    byId('criteria').append(label);
  });
  byId('flags').querySelectorAll('label').forEach(label=>label.remove());
  current.failure_checks.forEach((text,i)=>{
    const label=document.createElement('label'), input=document.createElement('input');
    input.type='checkbox';input.value=String(i+1);label.append(input,document.createTextNode(' '+text));byId('flags').append(label);
  });
  byId('mark').hidden=false;
  update();
}
function start(event) {
  event.preventDefault();
  const eligible=cases.filter(c=>!select.value||c.persona===select.value);
  current=cases.find(c=>c.id===caseChoice.value)||pick(eligible);started=new Date().toISOString();runId=crypto.randomUUID();
  byId('task').textContent=current.task;
  byId('question').hidden=false;byId('mark').hidden=true;byId('finish').disabled=false;
  byId('answer').readOnly=false;byId('answer').value='';byId('notice').textContent='';
  byId('start').disabled=true;
}
function download() {
  const receipt = {schema:'curriculum-human-observation.v1',source_revision:'bbeadfe17683104f1cefe6bbd226fbb6de5a6870',
    run_id:runId,case_id:current.id,persona:current.persona,client:'human',started_utc:started,answered_utc:finished,
    answer:byId('answer').value,graded_utc:new Date().toISOString(),...update(),
    failure_checks:[...document.querySelectorAll('#flags input:checked')].map(input=>Number(input.value))};
  const url=URL.createObjectURL(new Blob([JSON.stringify(receipt,null,2)+'\n'],{type:'application/json'}));
  const a=document.createElement('a');a.href=url;a.download='curriculum-observation-'+runId+'.json';a.click();
  setTimeout(()=>URL.revokeObjectURL(url),2000);
  byId('notice').textContent='Observation ready to save. You can now start another task.';
  byId('start').disabled=false;
}
async function initialise() {
  const docs=await Promise.all(['cases','persona-cases'].map(async name=>{
    const response=await fetch('evaluation/'+name+'.json');
    if(!response.ok)throw Error('Could not open '+name);
    return response.json();
  }));
  cases=docs.flatMap(doc=>doc.cases);
  select.append(option('','Blind task from any constituent'));
  for(const persona of [...new Set(cases.map(c=>c.persona))].sort((a,b)=>a.localeCompare(b,'en-GB')))select.append(option(persona,persona));
  function tasks(preferred) {
    caseChoice.replaceChildren(option('','Choose a random task'));
    if (select.value) for(const item of cases.filter(c=>c.persona===select.value)) {
      caseChoice.append(option(item.id,(item.task_type||'Worked question')+' · '+item.id));
    }
    if(preferred)caseChoice.value=preferred;
  }
  const initial = new URLSearchParams(location.search);
  const requested = cases.find(c=>c.id===initial.get('case'));
  select.value=requested?.persona||initial.get('persona')||'';
  tasks(requested?.id);
  select.addEventListener('change',()=>tasks());
  byId('start').disabled=false;
  byId('choose').addEventListener('submit',start);
  byId('finish').addEventListener('click',openMark);
  byId('export').addEventListener('click',download);
}
initialise().catch(error=>{byId('notice').textContent=error.message;});
