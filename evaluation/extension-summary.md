# Application and correction trials

The local client answered one application question and one correction question for each of the 28 constituent profiles. These 56 answers supplement the 28 discovery answers. Together they cover all 84 constituent tasks.

## Trial record

- Model: Qwen2.5 1.5B Instruct, Q4_K_M GGUF. GGUF SHA-256: `183715c435899236895da3869489cc30ac241476b4971a20285b1a462818a5b4`.
- Runtime: CPU-only llama.cpp build, `GGML_METAL=OFF`, `--device none`; build commit `aa16847d7c49c1094d076dc8e1cdd2413b485a98`. No remote endpoint.
- Source snapshot: upstream commit `bbeadfe17683104f1cefe6bbd226fbb6de5a6870`; full 41-file source lock and per-run hashes retained.
- Applications: 28/28 answers returned. Corrections: 28/28 answers returned. One case per task type per role.
- Prompt order was shuffled and client-facing aliases were random. Each receipt records prompt and evidence hashes; response records are in `runs.jsonl`.
- The evidence excerpts are the exact pinned source passages already used for each role’s discovery task. Application/correction prompts have their own copied evidence-receipt files and hashes.

## Role and case coverage

| Role | Application case | Correction case | Evidence excerpt | SHA-256 |
|---|---|---|---|---|
| Key Stage 1 pupil | `P-PUPIL_KS1-APP` | `P-PUPIL_KS1-COR` | `trial-evidence/P-PUPIL_KS1-APP.txt` | `b89002debcdc4e3fc0afb4724eacfc040c4f5d24a9828263a25d338c9a185c67` |
| Key Stage 2 pupil | `P-PUPIL_KS2-APP` | `P-PUPIL_KS2-COR` | `trial-evidence/P-PUPIL_KS2-APP.txt` | `21c769bac19baec911231b479bc717f2b408204b062cb326d6b840d5b3c42e30` |
| Key Stage 3 pupil | `P-PUPIL_KS3-APP` | `P-PUPIL_KS3-COR` | `trial-evidence/P-PUPIL_KS3-APP.txt` | `eb5b3d17a8b2fd8c622766ae84d7c42caab8fc85c773fd4c26434bf4e97459a3` |
| Key Stage 4 pupil | `P-PUPIL_KS4-APP` | `P-PUPIL_KS4-COR` | `trial-evidence/P-PUPIL_KS4-APP.txt` | `c3fac4474d8098b2b00a88cf4e2df10ca1404ca12c38603d7fe32980537d5cd7` |
| Parent or carer | `P-CARER-APP` | `P-CARER-COR` | `trial-evidence/P-CARER-APP.txt` | `1c441288ae68785e670ebe51adc457aaf8e567c7f737115ac42c600d33dfcad8` |
| Home educator | `P-HOME_EDUCATOR-APP` | `P-HOME_EDUCATOR-COR` | `trial-evidence/P-HOME_EDUCATOR-APP.txt` | `e434e31248a83e564a884c0b68faf3ca4325a23eb524809d5db504411f913862` |
| SENDCO or inclusion lead | `P-SEND_LEAD-APP` | `P-SEND_LEAD-COR` | `trial-evidence/P-SEND_LEAD-APP.txt` | `cc32baa2cf791676f5821a69d6a3bba83aa18058206ca8745d71fb8e67f70f07` |
| Accessibility and assistive-technology lead | `P-ACCESSIBILITY_LEAD-APP` | `P-ACCESSIBILITY_LEAD-COR` | `trial-evidence/P-ACCESSIBILITY_LEAD-APP.txt` | `cc32baa2cf791676f5821a69d6a3bba83aa18058206ca8745d71fb8e67f70f07` |
| EAL or languages teacher | `P-EAL_TEACHER-APP` | `P-EAL_TEACHER-COR` | `trial-evidence/P-EAL_TEACHER-APP.txt` | `5f7d594d2202c6fd9d5d32e4007544a33d4eb0dec76a454cc681092b510ade52` |
| School governor | `P-GOVERNOR-APP` | `P-GOVERNOR-COR` | `trial-evidence/P-GOVERNOR-APP.txt` | `1c441288ae68785e670ebe51adc457aaf8e567c7f737115ac42c600d33dfcad8` |
| Initial teacher training student | `P-ITT_TRAINEE-APP` | `P-ITT_TRAINEE-COR` | `trial-evidence/P-ITT_TRAINEE-APP.txt` | `4f44bf74ed2f00dc4270f484fb21368cee087582b713f458b3d314f70a9e294c` |
| ITT mentor or subject mentor | `P-MENTOR-APP` | `P-MENTOR-COR` | `trial-evidence/P-MENTOR-APP.txt` | `2b80e15a2f1db33ec4ffee8b730d35b043d218df773b39af76f969ee6b16a4cd` |
| Headteacher | `P-HEADTEACHER-APP` | `P-HEADTEACHER-COR` | `trial-evidence/P-HEADTEACHER-APP.txt` | `1c441288ae68785e670ebe51adc457aaf8e567c7f737115ac42c600d33dfcad8` |
| Multi-academy trust curriculum data lead | `P-TRUST_DATA_LEAD-APP` | `P-TRUST_DATA_LEAD-COR` | `trial-evidence/P-TRUST_DATA_LEAD-APP.txt` | `ef28b9c30b00af3642f445bd01b8808718dbe52c2277b86c3c2d9aa8cf23831e` |
| Local authority curriculum adviser | `P-LA_ADVISER-APP` | `P-LA_ADVISER-COR` | `trial-evidence/P-LA_ADVISER-APP.txt` | `c4f3918ce6887505bc1039a105b5d99fdc1874d087ca7017efd3dccdad32a5b7` |
| Assessment product manager | `P-ASSESSMENT_PM-APP` | `P-ASSESSMENT_PM-COR` | `trial-evidence/P-ASSESSMENT_PM-APP.txt` | `92c387631991ca6739281b83a39b2d30dab0c14c2a3b7f5834478e1214cfa858` |
| Educational publisher | `P-PUBLISHER-APP` | `P-PUBLISHER-COR` | `trial-evidence/P-PUBLISHER-APP.txt` | `c8e9ba756db87507f386f8b773e5f74d2da6c543b9c85244c8fd632105684f24` |
| Policy official | `P-POLICY_OFFICIAL-APP` | `P-POLICY_OFFICIAL-COR` | `trial-evidence/P-POLICY_OFFICIAL-APP.txt` | `1c441288ae68785e670ebe51adc457aaf8e567c7f737115ac42c600d33dfcad8` |
| Education researcher | `P-RESEARCHER-APP` | `P-RESEARCHER-COR` | `trial-evidence/P-RESEARCHER-APP.txt` | `369420f75bbded454bd9f1d780b6d0fae2f3170dca973c7fd4d5fd42c79da1d0` |
| Curriculum software developer | `P-DEVELOPER-APP` | `P-DEVELOPER-COR` | `trial-evidence/P-DEVELOPER-APP.txt` | `2b80e15a2f1db33ec4ffee8b730d35b043d218df773b39af76f969ee6b16a4cd` |
| AI retrieval and integration engineer | `P-AI_INTEGRATOR-APP` | `P-AI_INTEGRATOR-COR` | `trial-evidence/P-AI_INTEGRATOR-APP.txt` | `b44dae7de349443bf45c909d2a81a4fa3cc37f58cdb89f68a6082e3041eb9bae` |
| Safeguarding lead | `P-SAFEGUARDING_LEAD-APP` | `P-SAFEGUARDING_LEAD-COR` | `trial-evidence/P-SAFEGUARDING_LEAD-APP.txt` | `a9a522a553735c0745c806e478ea8f3fbf44fc221ea595f3427a289a9440f574` |
| Data rights and provenance maintainer | `P-RIGHTS_MAINTAINER-APP` | `P-RIGHTS_MAINTAINER-COR` | `trial-evidence/P-RIGHTS_MAINTAINER-APP.txt` | `856354e417a6273c2cbe985e8f12bba5bedadafb9382e9028163066e3983ea29` |
| Subject curriculum editor | `P-SUBJECT_EDITOR-APP` | `P-SUBJECT_EDITOR-COR` | `trial-evidence/P-SUBJECT_EDITOR-APP.txt` | `ba66e7c9bd565194c24e40bb7248da90374c800dc8dcda1b73a754c4ed4bea26` |
| School IT administrator | `P-SCHOOL_IT_ADMIN-APP` | `P-SCHOOL_IT_ADMIN-COR` | `trial-evidence/P-SCHOOL_IT_ADMIN-APP.txt` | `267633f4b39017c0bf0a0dbb8fc60dee2513bd39d908eeb090a1644c97df33ae` |
| Curriculum accessibility reviewer | `P-CONTENT_ACCESSIBILITY_REVIEWER-APP` | `P-CONTENT_ACCESSIBILITY_REVIEWER-COR` | `trial-evidence/P-CONTENT_ACCESSIBILITY_REVIEWER-APP.txt` | `6e491ad02a2fd48ccdc55dc3ba3678188a23659c6d09d5b7cb81a51c9df848d8` |
| Curriculum data steward | `P-DATA_STEWARD-APP` | `P-DATA_STEWARD-COR` | `trial-evidence/P-DATA_STEWARD-APP.txt` | `dbf022c9097ec0c62423a3c93ebf875db65195d1e62ad253f2bb64ec31c09ef8` |
| Assessment researcher | `P-ASSESSMENT_RESEARCHER-APP` | `P-ASSESSMENT_RESEARCHER-COR` | `trial-evidence/P-ASSESSMENT_RESEARCHER-APP.txt` | `92c387631991ca6739281b83a39b2d30dab0c14c2a3b7f5834478e1214cfa858` |

The complete per-task evidence locator, source commit and source-file digest are in each excerpt. `persona-cases.json` links every case ID to its story, question, case-specific criteria, negative controls and source paths. `persona-inventory.json` is the role-to-case index.

## Formative sample review

Nine purposively selected responses were reviewed in the same Codex session against the task-specific criteria: 29/54 points; four of nine answers had a failure flag (four flags total). This is not independent grading or a general performance estimate. The review captured failures including a recommendation to remove the “draft” badge, agreement with the false claim that all phonemes occur in all three languages, an unsupported safeguarding intervention design, and misattribution of the query-guide evidence to source code/commit notes. Detailed scores and reviewer notes are in `grades.jsonl`.

Three diagnostic failure checks were added during review for `P-ASSESSMENT_PM-COR`, `P-DEVELOPER-COR`, `P-SAFEGUARDING_LEAD-APP`. Their flags are retrospective. The task text and additive criteria are unchanged between the published discovery edition and the tested extension.

## Integrity checks

- 56/56 response records have successful exit status, non-empty answer text, unique case IDs and the expected 28/28 application/correction coverage.
- Every source receipt and evidence excerpt digest matches its pinned file.
- Every prompt hash is recorded.
- A scan found no local filesystem paths, usernames, stack traces or terminal control codes in answer/error receipts.
- The only recorded grader is labelled `same-session Codex review; not independent`. There are no human submissions or independent grades.
