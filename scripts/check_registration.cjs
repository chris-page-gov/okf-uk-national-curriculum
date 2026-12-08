// Verify the catalogue, the Reader selector and the public browser launch from the directory.
const assert = require('node:assert/strict');
const {createHash} = require('node:crypto');
const fs = require('node:fs');
const {chromium, expect} = require('@playwright/test');
const producer = 'https://chris-page-gov.github.io/okf-uk-national-curriculum/';
const explorer = 'https://chris-page-gov.github.io/okf-explorer/';
async function read(context,url) {
  const response = await context.request.get(url);
  assert.equal(response.status(),200,url);
  return response.body();
}
function checkRegistryEntry(registry, semantic, descriptor, semanticDescriptor) {
  const entries = registry.bundles.filter(bundle => bundle.url === descriptor);
  assert.equal(entries.length, 1, descriptor);
  assert.equal(entries[0].semantic_url, semanticDescriptor);
  const semanticEntries = semantic['@graph'].flatMap(node => node.bundles || []).filter(bundle =>
    bundle['@id'] === entries[0].id && bundle.descriptor.includes(descriptor));
  assert.equal(semanticEntries.length, 1, semanticDescriptor);
  assert(semanticEntries[0].semanticDescriptor.includes(semanticDescriptor));
  return entries[0];
}
async function launchFromCatalogue(page, title, descriptor) {
  await page.goto(explorer + 'docs/onboarding/examples.html');
  const heading = page.getByRole('heading', {name:title, exact:true});
  await expect(heading).toBeVisible();
  const launch = heading.locator('xpath=following::a[normalize-space()="Open in Explorer"][1]');
  assert.equal(new URL(await launch.getAttribute('href'), page.url()).searchParams.get('bundle'), descriptor);
  await launch.click();
}
async function run() {
  const browser = await chromium.launch({channel:'chrome'});
  try {
    const context = await browser.newContext();
    const page = await context.newPage();
    const errors = [];
    page.on('pageerror', e => errors.push(String(e)));
    const descriptor = producer + 'okf-explorer.json';
    const digest = createHash('sha256').update(await read(context,descriptor)).digest('hex');
    const api = 'https://api.github.com/repos/chris-page-gov/okf-explorer';
    const revision = process.env.EXPLORER_REVISION || JSON.parse(await read(context,api + '/commits/main')).sha;
    assert.match(revision,/^[0-9a-f]{40}$/);
    const deployments = JSON.parse(await read(context,api + '/deployments?environment=github-pages&per_page=20'));
    const deployment = deployments.find(d => d.sha === revision);
    assert(deployment,'No Explorer Pages deployment for ' + revision);
    assert.equal(JSON.parse(await read(context,deployment.statuses_url))[0].state,'success');
    const raw = 'https://raw.githubusercontent.com/chris-page-gov/okf-explorer/' + revision + '/';
    async function published(name) {
      const [live, committed] = await Promise.all([read(context,explorer + name),read(context,raw + name)]);
      assert(live.equals(committed),'Explorer Pages differs from the deployed revision: ' + name);
      return JSON.parse(live);
    }
    const registry = await published('okf-registry.json');
    const semantic = await published('okf-registry.jsonld');
    checkRegistryEntry(registry, semantic, descriptor, producer + 'okf-bundle.yamlld');
    const comparisonDescriptor = producer + 'data/ai-comparison-explorer.json';
    const comparisonSemantic = producer + 'data/ai-comparison.yamlld';
    const comparison = checkRegistryEntry(registry, semantic, comparisonDescriptor, comparisonSemantic);
    const directory = await published('okf-public-access.json');
    const entry = directory.bundles.find(b => b.descriptor === descriptor);
    assert.equal(entry.descriptor_sha256,digest);
    assert.equal(entry.raw_descriptor_sha256,createHash('sha256').update(await read(context,entry.equivalent_raw_descriptor)).digest('hex'));
    await read(context,entry.semantic_descriptor);
    const packet = producer + 'data/ai-comparison.json';
    assert.equal(entry.artefacts.evidence_packet, packet);
    await launchFromCatalogue(page, 'Draft national curriculum for England', descriptor);
    await expect(page.getByText('7,932',{exact:true}).first()).toBeVisible({timeout:40000});
    await expect(page.getByText('38,918',{exact:true}).first()).toBeVisible();
    // Search before opening the comparison, so browser history cannot provide the entry.
    await page.getByPlaceholder('Bundle or descriptor URL').fill(comparison.title);
    const suggestion = page.getByRole('button').filter({has:page.getByText(comparisonDescriptor,{exact:true})});
    await suggestion.click({timeout:20000});
    await expect(page.locator('.title-block p')).toHaveText(comparison.title,{timeout:40000});
    assert.equal(new URL(page.url()).searchParams.get('bundle'), comparisonDescriptor);
    await launchFromCatalogue(page, comparison.title, comparisonDescriptor);
    await expect(page.locator('.title-block p')).toHaveText(comparison.title,{timeout:40000});
    const workedMapping = new URL(page.url());
    workedMapping.hash = 'records/eng-oecd-ks1-output.md';
    await page.goto(workedMapping.href);
    await expect(page.locator('body')).toContainText('Source locator · L818');
    await expect(page.locator('body')).toContainText('Target locator · Chapter 5, Engage with AI 3');
    await page.getByRole('button',{name:'Graph',exact:true}).last().click();
    await expect(page.locator('body')).toContainText('4 nodes · 3 relationships');
    await page.goto(entry.walkthrough + '?case=P-SUBJECT_EDITOR-APP');
    await expect(page.locator('#guide')).toBeVisible();
    await expect(page.locator('#links')).toContainText('classify future outcomes');
    assert.deepEqual(errors,[]);
    const receipt = {status:'passed',explorer_revision:revision,explorer_pages_deployment:deployment.id,descriptor,sha256:digest,reader_registry:true,
      semantic_registry:true,public_directory:true,learning_catalogue_launch:true,
      records:7932,relationships:38918,walkthrough:page.url(),browser:browser.version(),page_errors:errors,
      comparison:{registry_id:comparison.id,descriptor:comparisonDescriptor,semantic_descriptor:comparisonSemantic,
        evidence_packet:packet,reader_selector:true,learning_catalogue_launch:true,walkthrough:workedMapping.href,
        visible_nodes:4,visible_relationships:3}};
    const output=JSON.stringify(receipt,null,2)+'\n';
    if(process.argv[2]) fs.writeFileSync(process.argv[2],output);
    process.stdout.write(output);
  } finally { await browser.close(); }
}
run().catch(error=>{console.error(error);process.exitCode=1;});
