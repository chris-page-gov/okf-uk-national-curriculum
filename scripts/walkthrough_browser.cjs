// Run all registered questions through installed Chrome using local or public bytes.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { spawn } = require('node:child_process');
const { once } = require('node:events');
const { chromium, expect } = require('@playwright/test');
const AxeBuilder = require('@axe-core/playwright').default;
const blindModels = ['qwen3-4b', 'qwen35-9b', 'gemma4-26b'];
const hostedModels = ['claude', 'gemini', 'copilot', 'codex'];
const curriculumSource = 'https://www.gov.uk/government/collections/national-curriculum';

async function checkAttempts(page, selector, attempts, review, c) {
  const maximum = 2 * c.weights.reduce((sum, value) => sum + value, 0);
  const displayed = await page.locator(selector + ' article').evaluateAll(articles => articles.map(a => ({
    model: a.dataset.model,
    title: a.querySelector('h5').textContent,
    score: a.querySelector('p').textContent,
    flags: [...a.querySelectorAll(':scope > ul li')].map(li => li.textContent),
    answer: a.querySelector('.recorded-answer').textContent,
    criteria: [...a.querySelectorAll('ol li')].map(li => li.textContent),
    recommendation: a.querySelector('.attempt-recommendation')?.textContent,
    evidence: [...a.querySelectorAll('details > a')].map(link => link.href.split('/evaluation/')[1]),
    sourceLinks: [...a.querySelectorAll('.recorded-source-links a')].map(link => ({
      label: link.textContent,
      url: link.href,
    })),
  })));
  assert.deepEqual(displayed, attempts.map(a => {
    const notes = a.criterion_notes ?? (a.marks === review.recommendation_record ? review.criterion_notes : []);
    return {
      model: a.model_key,
      title: a.title,
      score: 'Score ' + a.scores.reduce((sum, value) => sum + value, 0) + '/6 · Weighted score ' + a.weighted + '/' + maximum,
      flags: a.flags,
      answer: a.answer,
      criteria: c.criteria.map((criterion, i) => criterion + ' · ' + a.scores[i] + '/2, weight ' +
        c.weights[i] + (notes[i] ?? '')),
      recommendation: a.recommendation,
      evidence: [a.run, a.marks],
      sourceLinks: a.source_links ?? [],
    };
  }));
}

async function localServer() {
  const code = [
    'from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer',
    'server = ThreadingHTTPServer(("127.0.0.1", 0), SimpleHTTPRequestHandler)',
    'print(server.server_port, flush=True)',
    'server.serve_forever()',
  ].join('\n');
  const process = spawn('python3', ['-c', code], {cwd: path.resolve(__dirname, '..'), stdio: ['ignore','pipe','ignore']});
  const [data] = await once(process.stdout, 'data');
  const port = Number(String(data).trim());
  assert(Number.isInteger(port) && port > 0);
  return {url: 'http://127.0.0.1:' + port + '/', close: () => process.kill()};
}

async function check(page, site, report) {
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  const url = new URL('walkthroughs.html', site);
  const response = await page.request.get(new URL('data/walkthroughs.json', site).href);
  assert.equal(response.status(), 200);
  const {cases} = await response.json();
  assert.equal(cases.length, 90);
  const comparisonFile = await page.request.get(new URL('data/walkthrough-comparisons.json', site).href);
  assert.equal(comparisonFile.status(), 200);
  const reviews = await comparisonFile.json();
  assert.equal(Object.keys(reviews).length, 84);
  assert.equal(Object.values(reviews).filter(r => r.attempts.length === 4).length, 22);
  const blindReviews = Object.values(reviews).filter(r => r.blind_attempts);
  assert.equal(blindReviews.length, 84);
  for (const review of blindReviews) {
    assert.deepEqual(review.blind_attempts.map(a => a.model_key), blindModels);
    assert(review.blind_recommendation.trim());
  }
  const hostedReviews = Object.values(reviews).filter(r => r.hosted_attempts);
  assert.equal(hostedReviews.length, 84);
  const hostedAnswerCount = hostedReviews.reduce((total, review) => total + review.hosted_attempts.length, 0);
  assert.equal(hostedAnswerCount, 336);
  const renderedSourceLinks = hostedReviews.flatMap(review => review.hosted_attempts.flatMap(attempt =>
    (attempt.source_links ?? []).map(link => ({model: attempt.model_key, ...link}))));
  assert.deepEqual(renderedSourceLinks.map(link => link.model).sort(), ['copilot', 'gemini', 'gemini', 'gemini']);
  assert(renderedSourceLinks.every(link => link.url === curriculumSource));
  for (const review of hostedReviews) {
    assert.deepEqual(review.hosted_attempts.map(a => a.model_key), hostedModels);
    assert(review.hosted_recommendation.trim());
  }
  await page.goto(url.href);
  await expect(page.locator('#guide')).toBeVisible();
  const accessibility = [];
  async function audit(state) {
    const result = await new AxeBuilder({page}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']).analyze();
    const issues = result.violations.map(v => ({id:v.id, impact:v.impact, targets:v.nodes.map(n => n.target)}));
    assert.deepEqual(issues, [], state + ': ' + JSON.stringify(issues));
    accessibility.push({state, automated_rules_passed:result.passes.length, violations:issues.length,
      incomplete_rules_requiring_review:result.incomplete.map(r => ({id:r.id,targets:r.nodes.map(n => n.target)}))});
  }
  await audit('desktop walkthrough');
  const observed = [];
  for (const c of cases) {
    if (await page.locator('#role').inputValue() !== c.persona) await page.locator('#role').selectOption(c.persona);
    await page.locator('#case').selectOption(c.id);
    await expect(page.locator('#heading')).toHaveText(c.question);
    await expect(page.locator('#answer')).toHaveText(c.answer);
    await expect(page.locator('#story')).toHaveText(c.story);
    await expect(page.locator('#steps li')).toHaveCount(4);
    await expect(page.locator('#steps li').first()).toContainText(c.milestones[0].action);
    await expect(page.locator('#steps li').last()).toContainText(c.milestones[1].action);
    await expect(page.locator('#argument a')).toHaveCount(c.sources.length + 2);
    await expect(page.locator('#criteria li')).toHaveCount(3);
    await expect(page.locator('#sources a')).toHaveCount(c.sources.length);
    await expect(page.locator('#taskLink')).toHaveAttribute('href','evaluation.html?case=' + c.id);
    const comparison = page.locator('#comparison');
    if (c.id.startsWith('P-')) {
      await expect(comparison).toBeVisible();
      assert.equal(new URL(await comparison.getAttribute('href')).hash, '#' + c.id.toLowerCase());
      const review = reviews[c.id];
      await expect(page.locator('#recommendation')).toHaveText(review.blind_recommendation ?? review.recommendation);
      const evidence = page.locator('#recommendation-evidence a');
      await expect(evidence).toHaveCount(c.sources.length + 1);
      assert((await evidence.first().getAttribute('href')).endsWith('/' + (review.blind_recommendation_record ?? review.recommendation_record)));
      await checkAttempts(page, '#attempts', review.attempts, review, c);
      if (review.blind_attempts) {
        await expect(page.locator('#blind-review')).toBeVisible();
        await expect(page.locator('#blind-comparison')).toHaveAttribute('href', /\/evaluation\/blind-model-comparison\.md$/);
        await checkAttempts(page, '#blind-attempts', review.blind_attempts, review, c);
        await expect(page.locator('#historical-recommendation p')).toHaveText(review.recommendation);
      } else {
        await expect(page.locator('#blind-review')).toBeHidden();
      }
      await expect(page.locator('#hosted-review')).toBeVisible();
      await expect(page.locator('#hosted-recommendation')).toHaveText(review.hosted_recommendation);
      const hostedReport = new URL(await page.locator('#hosted-comparison').getAttribute('href'));
      assert(hostedReport.pathname.endsWith('/evaluation/hosted/comparison.md'));
      assert.equal(hostedReport.hash, '#' + c.id.toLowerCase());
      await expect(page.locator('#hosted-evidence a').first()).toHaveAttribute('href', /\/evaluation\/hosted\/recommendations\.json$/);
      await checkAttempts(page, '#hosted-attempts', review.hosted_attempts, review, c);
    } else {
      await expect(page.locator('#model-review')).toBeHidden();
      await expect(page.locator('#attempts article')).toHaveCount(0);
      await expect(page.locator('#hosted-attempts article')).toHaveCount(0);
    }
    assert.equal(await page.locator('#predicate').inputValue(), c.predicate);
    const rows = page.locator('#links li');
    const size = await rows.count();
    assert(size > 0 && size <= 5);
    const proofs = await rows.locator('a.proof').evaluateAll(anchors => anchors.map(a => a.href));
    assert(proofs.every(href => {
      const p = new URL(href).searchParams;
      return p.get('predicate') === c.predicate && [p.get('id'), p.get('other')].includes(c.anchor);
    }));
    observed.push(c.id);
  }
  const selection = 'P-SUBJECT_EDITOR-APP';
  await page.goto(url.href + '?case=' + selection + '#hosted-review');
  await expect(page.locator('#count')).toContainText('1 relationship');
  await expect(page.locator('#hosted-title')).toBeInViewport();
  for (const summary of await page.locator('#hosted-attempts summary').all()) await summary.click();
  await audit('expanded desktop hosted answers');
  if (blindReviews.length) {
    for (const summary of await page.locator('#blind-attempts summary').all()) {
      await summary.click();
    }
    await audit('expanded desktop blind first answers');
    await page.locator('#historical-attempts > summary').click();
  }
  await page.locator('#attempts article').nth(2).locator('summary').click();
  await expect(page.locator('#attempts article').nth(2).locator('.recorded-answer')).toBeVisible();
  await page.locator('#links li .pivot').last().click();
  assert(new URL(page.url()).searchParams.has('focus'));
  await expect(page.locator('#focusLine')).toContainText('classify future outcomes');
  await page.goBack();
  await page.locator('#links .proof').first().click();
  await expect(page.locator('#assertion a').first()).toHaveAttribute('href', /bbeadfe17683104f1cefe6bbd226fbb6de5a6870.*#L/);
  await page.goBack();
  await expect(page.locator('#case')).toHaveValue(selection);
  await page.locator('#scope').selectOption('all');
  await expect(page.locator('#count')).toContainText('38,918 relationships');
  await page.getByRole('button', {name: 'Next', exact:true}).click();
  await expect(page.locator('#count')).toContainText('page 2');
  await page.locator('#more summary').first().click();
  for (const [dimension, value] of [['subject','Mathematics'], ['year','Year 5']]) {
    await page.locator('#' + dimension + ' summary').click();
    await page.getByRole('checkbox', {name: value, exact:true}).check();
  }
  await page.locator('#predicate').selectOption('includesContentDescriptor');
  await page.locator('#edgeRule').selectOption('both');
  const filtered = await page.locator('#count').innerText();
  assert(/^[1-9]/.test(filtered));
  await audit('filtered desktop graph');
  const bookmark = page.url();
  await page.reload();
  await expect(page.locator('#count')).toHaveText(filtered);
  await expect(page.getByRole('checkbox', {name: 'Year 5', exact:true})).toBeChecked();
  await page.getByRole('checkbox', {name: 'Year 6', exact:true}).check();
  assert.deepEqual(new URL(page.url()).searchParams.getAll('year'), ['Year 5', 'Year 6']);
  await page.locator('#q').fill('unmatched-record-zz99');
  await page.locator('#q').press('Tab');
  await expect(page.locator('#count')).toContainText('No relationships');
  await page.getByRole('button', {name:'Restore worked view'}).click();
  await expect(page.locator('#count')).toContainText('1 relationship');
  await page.locator('#graph').scrollIntoViewIfNeeded();
  const desktop = await page.locator('#links li').first().locator('.node').evaluateAll(nodes => nodes.map(node => ({x:node.offsetLeft,y:node.offsetTop})));
  assert(desktop[1].x > desktop[0].x);
  if (report) await page.locator('#graph').screenshot({path: path.join(path.dirname(report),'walkthrough-desktop.png')});
  await page.setViewportSize({width:390, height:844});
  const mobile = await page.locator('#links li').first().locator('.node').evaluateAll(nodes => nodes.map(node => ({x:node.offsetLeft,y:node.offsetTop})));
  assert(mobile[1].y > mobile[0].y);
  await audit('mobile walkthrough');
  for (const c of cases) {
    await page.locator('#role').selectOption(c.persona);
    await page.locator('#case').selectOption(c.id);
    if (c.id.startsWith('P-')) {
      const review = reviews[c.id];
      for (const [selector, attempts] of [
        ['#blind-attempts', review.blind_attempts ?? []],
        ['#hosted-attempts', review.hosted_attempts],
      ]) {
        for (const attempt of attempts) {
          const card = page.locator(selector).locator('article[data-model="' + attempt.model_key + '"]');
          await card.locator('summary').click();
          await expect(card.locator('.recorded-answer')).toBeVisible();
          await expect(card.locator('.recorded-answer')).toHaveText(attempt.answer);
          await expect(card.locator('ol li p')).toHaveText(attempt.criterion_notes);
          await expect(card.locator('.attempt-recommendation')).toHaveText(attempt.recommendation);
          for (const {label, url} of attempt.source_links ?? []) {
            const source = card.getByRole('link', {name: label, exact: true});
            await expect(source).toBeVisible();
            await expect(source).toHaveAttribute('href', url);
          }
        }
      }
      if (review.blind_attempts) await page.locator('#historical-attempts > summary').click();
      const gemma = page.locator('#attempts article').nth(2);
      await gemma.locator('summary').click();
      await expect(gemma.locator('.recorded-answer')).toHaveText(review.attempts[2].answer);
      await expect(page.locator('#recommendation')).toBeVisible();
      if (c.id === selection && review.blind_attempts) await audit('expanded mobile blind first answers');
      if (c.id === selection) await audit('expanded mobile hosted answers');
    }
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'Mobile overflow ' + c.id);
  }
  if (report) await page.locator('#graph').screenshot({path: path.join(path.dirname(report),'walkthrough-mobile.png')});
  await page.goto(site + '?subject=Computing&stage=Key+Stage+1&q=misleading');
  await expect(page.locator('#message')).toContainText('record');
  await page.locator('#filteredGraph').click();
  await expect(page.locator('#page-title')).toHaveText('Explore the filtered curriculum');
  await expect(page.locator('#count')).toContainText('relationships');
  assert.equal(await page.locator('#timeline').isVisible(), false);
  const bridge = new URL(page.url()).searchParams;
  assert.equal(bridge.get('subject'), 'Computing');
  assert.equal(bridge.get('stage'), 'Key Stage 1');
  assert.equal(bridge.get('q'), 'misleading');
  await audit('mobile atlas selection');
  await page.goto(url.href + '?case=does-not-exist');
  await expect(page.locator('#load')).toContainText('Unknown question');
  assert.deepEqual(errors, []);
  return {status:'passed', source:site, questions:observed, checked:observed.length, mobile_width:390,
    blind_comparison_questions:blindReviews.length,
    hosted_comparison_questions:hostedReviews.length, hosted_comparison_answers:hostedAnswerCount,
    cases_without_horizontal_overflow:cases.length, complete_graph_edges:38918, sample_bookmark:bookmark,
    filtered_result:filtered, assertion_verified:true, accessibility, console_errors:errors};
}
async function checkComparison(context, site) {
  const comparison = await context.newPage();
  try {
    await comparison.goto(new URL('ai-comparison.html', site).href);
    await expect(comparison.locator('#comparison')).toBeVisible();
    await comparison.locator('select[name="subject"]').selectOption('Citizenship');
    await expect(comparison.locator('#counts')).toHaveText(/^1–[1-9]\d* of [1-9]\d*$/);
    await expect(comparison.locator('#results a[href*="github.com"]').first()).toHaveAttribute('href', /bbeadfe17683104f1cefe6bbd226fbb6de5a6870.*#L/);
    const selected = await comparison.locator('#counts').innerText();
    await comparison.reload();
    await expect(comparison.locator('#counts')).toHaveText(selected);
    await expect(comparison.locator('select[name="subject"]')).toHaveValue('Citizenship');
    await comparison.locator('#view').selectOption('frameworks');
    await comparison.getByText('Spot where AI influences everyday activity', {exact:true}).click();
    await expect(comparison.locator('#results')).toContainText('Analyse effects on beliefs');
    await comparison.locator('#view').selectOption('partitions');
    await comparison.locator('select[name="subject"]').selectOption('Music');
    await expect(comparison.locator('#results')).toContainText('contextual sample');
    await comparison.locator('#view').selectOption('progression');
    await expect(comparison.locator('#results > li')).toHaveCount(4);
    await expect(comparison.locator('#results')).toContainText('Pupils are not required to operate AI tools independently');
    await comparison.locator('#view').selectOption('ledger');
    await comparison.locator('select[name="subject"]').selectOption('Music');
    await comparison.getByRole('button', {name:'Next', exact:true}).click();
    await expect(comparison.locator('#counts')).toHaveText(/^11–20 of /);
    await comparison.setViewportSize({width:390,height:844});
    const overflow = await comparison.locator('body').evaluate(body => body.scrollWidth > innerWidth + 1);
    assert(!overflow, 'Comparison ledger overflows on a phone');
  } finally { await comparison.close(); }
}
async function main() {
  const [target='--local', report] = process.argv.slice(2);
  const server = target === '--local' ? await localServer() : null;
  let browser;
  try {
    browser = await chromium.launch({channel:'chrome'});
    const context = await browser.newContext({viewport:{width:1280,height:900}});
    const page = await context.newPage();
    const result = await check(page, server?.url || target, report);
    await checkComparison(context, server?.url || target);
    if (report) fs.writeFileSync(report, JSON.stringify(result, null, 2) + '\n');
    console.log(result.checked + ' question journeys passed on desktop and mobile; ' + result.filtered_result);
  } finally {try { await browser?.close(); } finally { server?.close(); }}
}
main().catch(error => {console.error(error); process.exitCode=1;});
