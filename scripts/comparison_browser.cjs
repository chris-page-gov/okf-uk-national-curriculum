// Exercise an evidence-bearing mapping through the existing OKF Explorer Reader.
const { chromium, expect } = require('@playwright/test');
const assert = require('node:assert/strict');
const fs = require('node:fs');

async function checkComparisonGraph(page, explorer, descriptor) {
  const url = new URL(explorer);
  const resource = new URL(descriptor);
  url.searchParams.set('bundle', resource.protocol === 'http:' && url.origin === resource.origin ? resource.pathname : resource.href);
  url.hash = 'records/eng-oecd-ks1-output.md';
  await page.goto(url.href);
  const body = page.locator('body');
  await expect(body).toContainText('Source locator · L818', {timeout:30000});
  await expect(body).toContainText('Target locator · Chapter 5, Engage with AI 3');
  await expect(body).toContainText('Awareness of misleading information');
  await page.getByRole('button',{name:'Graph',exact:true}).last().click();
  await expect(body).toContainText('4 nodes · 3 relationships');
  await expect(body).toContainText('Independent curriculum comparison');
  await expect(body).toContainText('Curriculum status');
  await expect(body).toContainText('Competency domain');
  const urls = await page.locator('a').evaluateAll(anchors => anchors.map(a => a.href));
  assert(urls.some(href => href.includes('bbeadfe17683104f1cefe6bbd226fbb6de5a6870') && href.endsWith('#L818')));
  assert(urls.some(href => href.includes('10.1787/65cd27d4-en')));
  const formats = ['yamlld','jsonld'];
  for (const format of formats) {
    const linked = new URL('ai-comparison.' + format,resource);
    url.searchParams.set('bundle', linked.protocol === 'http:' && url.origin === linked.origin ? linked.pathname : linked.href);
    url.hash = 'records/eng-oecd-ks1-output.md';
    await page.goto(url.href);
    await expect(body).toContainText('Decide whether to keep, edit or discard an output',{timeout:30000});
    await page.getByRole('button',{name:'Graph',exact:true}).last().click();
    await expect(body).toContainText('4 nodes · 3 relationships');
    await expect(body).toContainText('Independent curriculum comparison');
    await expect(body).toContainText('Competency domain');
  }
  return {descriptor:resource.href, case:'eng-oecd-ks1-output', visible_nodes:4, visible_relationships:3,
    curriculum_source_line:818, framework_locator:'Chapter 5, Engage with AI 3, printed p. 29',
    direct_semantic_formats:formats, native_facets:['Curriculum status','Competency domain']};
}

if (require.main === module) {
  (async () => {
    const [explorer, descriptor, report] = process.argv.slice(2);
    const browser = await chromium.launch({channel:'chrome'});
    try {
      const page = await browser.newPage();
      const receipt = await checkComparisonGraph(page,explorer,descriptor);
      if (report) fs.writeFileSync(report, JSON.stringify(receipt,null,2)+'\n');
      console.log(JSON.stringify(receipt));
    } finally {await browser.close();}
  })().catch(error => {console.error(error);process.exitCode=1;});
}
module.exports = {checkComparisonGraph};
