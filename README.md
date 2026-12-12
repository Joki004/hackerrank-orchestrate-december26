# HackerRank Orchestrate - December 2026

## Are the Campaigns Working?

Build an agent that tells a marketing agency where to spend its clients’ remaining campaign budgets.

Across 30 client campaigns, decide which ads to fund, where to run them, and how much to spend. Use each client’s goal, the metric they need to protect, and the evidence available at the decision date.

Inspect the copy, image, or video when it could change your recommendation. Use completed A/B comparisons to explain what the evidence supports, or propose a future test when the client needs more evidence.

Read [`problem_statement.md`](./problem_statement.md) for the complete challenge contract.

---

## Quick Start

Clone the repository and open it at the root.

```bash
git clone https://github.com/interviewstreet/hackerrank-orchestrate-december26.git
cd hackerrank-orchestrate-december26
```

Start your AI coding tool from the repository root. Follow the per-turn logging format in [`AGENTS.md`](./AGENTS.md).

Build your agent and evaluator in `code/`. Use the Python starter files or another language, and document your setup and run commands in your solution README.

- Read the supplied files in `dataset/` and use the sample requests and worked plans to check your implementation.
- Generate one campaign plan for each request in `dataset/marketing_requests.csv`. Write the generated file to `output.csv` in the repository root.
- Run your evaluator on the agent traces for the scored requests and include the results in `code.zip`.

After implementing the Python starter, run it with the command below.

```bash
python3 code/main.py
```

The blank template at [`dataset/output.csv`](./dataset/output.csv) shows the required header. Submit the `output.csv` generated at the repository root.

---

## Dataset

The supplied performance figures are synthetic. Each request is a separate client decision from the campaign archive. Use `case_id` to find the evidence for that request and `campaign_id` to find the shared brief.

| File or folder | Contents |
| --- | --- |
| [`marketing_requests.csv`](./dataset/marketing_requests.csv) | 500 scored requests with decision dates, budgets, and metric rules |
| [`sample_marketing_requests.csv`](./dataset/sample_marketing_requests.csv) | 37 sample requests |
| [`sample_output.csv`](./dataset/sample_output.csv) | 37 worked plans matched to the sample requests by `case_id` |
| [`campaign_briefs/`](./dataset/campaign_briefs/) | Goals, target audiences, success criteria, budgets, and deadlines for 30 campaigns |
| [`ads.sqlite`](./dataset/ads.sqlite) | Client and competitor ad copy, call-to-action labels, and media paths |
| [`media/`](./dataset/media/) | Creative assets referenced in the ad catalog |
| [`case_scopes.sqlite`](./dataset/case_scopes.sqlite) | Markets, audiences, placements, eligibility, and scope caps |
| [`delivery_report.sqlite`](./dataset/delivery_report.sqlite) | Ads that ran, delivery dates, impressions, engagement, and spend |
| [`outcome_reports.sqlite`](./dataset/outcome_reports.sqlite) | Funnel counts and qualifying outcomes by reporting date |
| [`secondary_reports.sqlite`](./dataset/secondary_reports.sqlite) | Secondary metric counts, denominators, and observation windows |
| [`ad_limits.sqlite`](./dataset/ad_limits.sqlite) | Ad-specific spending and fulfillment limits |
| [`ab_tests.sqlite`](./dataset/ab_tests.sqlite) | Completed A/B comparisons and the deliveries assigned to each arm |
| [`video_segment_metrics.sqlite`](./dataset/video_segment_metrics.sqlite) | Playback and CTA engagement by timestamp range for selected videos |
| [`output.csv`](./dataset/output.csv) | Blank submission template |

See the [problem statement](problem_statement.md#input) for how to use the request fields and reporting cutoff.

---

## Output

Write `output.csv` with these columns in this exact order.

```text
case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale
```

Include exactly 500 data rows, one per scored `case_id`. Each plan gives the recommended ad variants, scopes, and amounts, plus the unallocated budget, supporting metrics and citations, and a brief rationale. Include a creative recommendation or A/B comparison where the request calls for one.

Each `_json` column holds a JSON array of objects. Use `[]` for an empty array, `null` for a pending or undefined value, and `0` for a measured zero. Use the [JSON field guide](./dataset/output_json.md) as references.

---

## Evaluation

Scoring considers whether each plan uses eligible ads and placements, reconciles to the request budget, and supports the client’s objective and secondary limit. It also considers whether the metrics, creative recommendations, comparison findings or test proposals, citations, and rationale follow from the evidence available by `as_of`.

Build and run an evaluator on your agent’s full scored run. Check how the agent retrieved evidence, reasoned about the available results, and reached its final decision. Include the following files in `code.zip`.

```text
evaluation/evaluation.md
evaluation/usage_report.md
```
---

## Chat Transcript

Keep an append-only `log.txt` beside `AGENTS.md`. Each turn should include `User Prompt`, `Agent Response Summary`, `Actions`, and `Context`. Mark any summaries, omissions, and redactions. Follow the [development transcript format](./AGENTS.md#development-transcript).

Export the coding-agent sessions you used to build the solution into `agent-trace.zip`. Put it alongside `log.txt` at the root of `chat_transcript.zip`. Follow the [trace export instructions](./agent_trace_instructions.md).

```text
chat_transcript.zip
├── log.txt
└── agent-trace.zip
```

---

## Packaging and Submission

| Item | Description |
| --- | --- |
| `code.zip` | Runnable agent, evaluator, and tools, plus prompts, dependencies, configuration templates, a solution README, scored agent traces, and both evaluation reports |
| `output.csv` | Generated campaign plans for the 500 scored requests |
| `chat_transcript.zip` | Development log and exported coding-agent session traces |

Include setup instructions and commands to reproduce `output.csv` and the evaluator results in your solution README. Explain how your agent uses comparisons, how your evaluator reviews decisions, and any nondeterminism that affects reproducibility.

From the repository root, archive the contents of `code/` so the reports land at `evaluation/evaluation.md` and `evaluation/usage_report.md` inside the ZIP. Follow the [Code ZIP instructions](SUBMISSION.md#code-zip) to exclude local files, and move any earlier `code.zip` aside before packaging.

**macOS and Linux**

```bash
(cd code && zip -r ../code.zip . -x '__pycache__/*' '*/__pycache__/*' '.venv/*' '*/.venv/*' 'node_modules/*' '*/node_modules/*')
```

**Windows PowerShell**

```powershell
Compress-Archive -Path .\code\* -DestinationPath .\code.zip
```

### Submit with Orchestrate MCP

1. Open the [December challenge](https://www.hackerrank.com/contests/hackerrank-orchestrate-december26/challenges/are-the-campaigns-working), click **Setup MCP**, and follow the instructions for your coding assistant. If prompted, sign in with the HackerRank account you registered with and authorize the connection.
2. Open this repository in your assistant. When your solution is ready, ask **“Help me prepare my December Orchestrate submission.”** Your assistant can check the live requirements and help prepare `code.zip`, `output.csv`, and `chat_transcript.zip` using [SUBMISSION.md](SUBMISSION.md).
3. Review the files, then ask **“Upload my prepared files and ask me before final submission.”** Check the file list and any warnings before confirming. After final submission, complete the AI interview before its deadline.

You can also upload directly on the challenge page. See [Step 3 · Submit your work](https://help.hackerrank.com/articles/3728112689-hackerrank-orchestrate?lang=en#step-3-submit-your-work) for both options.

```
hackerrank-orchestrate-december26
├─ .idea
│  ├─ hackerrank-orchestrate-december26.iml
│  ├─ inspectionProfiles
│  │  ├─ profiles_settings.xml
│  │  └─ Project_Default.xml
│  ├─ modules.xml
│  ├─ vcs.xml
│  └─ workspace.xml
├─ AGENTS.md
├─ agent_trace_instructions.md
├─ code
│  ├─ evaluation
│  │  ├─ evaluation.md
│  │  ├─ main.py
│  │  └─ usage_report.md
│  └─ main.py
├─ dataset
│  ├─ ab_tests.sqlite
│  ├─ ads.sqlite
│  ├─ ad_limits.sqlite
│  ├─ campaign_briefs
│  │  ├─ amazon.md
│  │  ├─ amul.md
│  │  ├─ apple.md
│  │  ├─ att.md
│  │  ├─ barnes-and-noble.md
│  │  ├─ bose.md
│  │  ├─ cadbury.md
│  │  ├─ chagee.md
│  │  ├─ cursor.md
│  │  ├─ dailyobjects.md
│  │  ├─ draftkings.md
│  │  ├─ fanout.md
│  │  ├─ flipkart.md
│  │  ├─ github.md
│  │  ├─ hersheys.md
│  │  ├─ ikea.md
│  │  ├─ jbl.md
│  │  ├─ linkedin.md
│  │  ├─ lovable.md
│  │  ├─ nike.md
│  │  ├─ nvidia.md
│  │  ├─ postman.md
│  │  ├─ puma.md
│  │  ├─ ramp.md
│  │  ├─ red-bull.md
│  │  ├─ renault.md
│  │  ├─ samsung.md
│  │  ├─ starbucks.md
│  │  ├─ stripe.md
│  │  └─ target.md
│  ├─ case_scopes.sqlite
│  ├─ delivery_report.sqlite
│  ├─ marketing_requests.csv
│  ├─ media
│  │  ├─ amazon
│  │  │  ├─ grocery-feeding-a-household-1075967455322605.mp4
│  │  │  └─ grocery-fiber-staples-1651592216504856.mp4
│  │  ├─ amul
│  │  │  ├─ nashik-scooping-parlour-1931441694681199.jpg
│  │  │  └─ parbhani-parlour-1705825387657865.jpg
│  │  ├─ anker-soundcore
│  │  │  ├─ aeroclip-open-ear-lifestyle-preview-1018299103893792.jpg
│  │  │  └─ aeroclip-reviewer-call-clarity-preview-2595000334340609.jpg
│  │  ├─ apple
│  │  │  ├─ android-trade-in-1059952120380116.jpg
│  │  │  └─ iphone-trade-in-1446205074020714.jpg
│  │  ├─ att
│  │  │  ├─ bring-your-phone-still-1448495016928983.jpg
│  │  │  └─ bring-your-phone-video-1001434886017838.mp4
│  │  ├─ barnes-and-noble
│  │  │  ├─ calico-critters-country-home-1589523562945412.mp4
│  │  │  └─ calico-critters-cozy-cottage-1540755104503237.mp4
│  │  ├─ best-buy
│  │  │  └─ garmin-holiday-smartwatch-gift-2496253980905304.jpg
│  │  ├─ bose
│  │  │  ├─ coastal-quietcomfort-headphones-4530401040552792.mp4
│  │  │  └─ coastal-sport-open-earbuds-2400310990780695.jpg
│  │  ├─ cadbury
│  │  │  ├─ secret-santa-jeff-15s-1869056634436699.mp4
│  │  │  ├─ secret-santa-jeff-6s-1654608049659933.mp4
│  │  │  └─ secret-santa-shushing-santa-10s-4489686971290814.mp4
│  │  ├─ chagee
│  │  │  ├─ tiramisu-teas-1-1714832280077078-01.jpg
│  │  │  ├─ tiramisu-teas-1-1714832280077078-02.jpg
│  │  │  ├─ tiramisu-teas-1-1714832280077078-03.jpg
│  │  │  ├─ tiramisu-teas-2-1891550318706123-01.jpg
│  │  │  ├─ tiramisu-teas-2-1891550318706123-02.jpg
│  │  │  └─ tiramisu-teas-2-1891550318706123-03.jpg
│  │  ├─ cursor
│  │  │  ├─ demo-first-review-1533986461599660.mp4
│  │  │  └─ review-agent-work-faster-1594766782215046.mp4
│  │  ├─ dailyobjects
│  │  │  ├─ stack-leatherette-camera-control-1737526587462512.mp4
│  │  │  ├─ stack-leatherette-fit-and-finish-2566306807184176-01.jpg
│  │  │  ├─ stack-leatherette-fit-and-finish-2566306807184176-02.jpg
│  │  │  ├─ stack-leatherette-fit-and-finish-2566306807184176-03.jpg
│  │  │  ├─ stack-leatherette-fit-and-finish-2566306807184176-04.jpg
│  │  │  ├─ stack-leatherette-fit-and-finish-2566306807184176-05.jpg
│  │  │  ├─ stack-leatherette-fit-and-finish-2566306807184176-06.jpg
│  │  │  ├─ stack-leatherette-fit-and-finish-2566306807184176-07.jpg
│  │  │  └─ stack-leatherette-fit-and-finish-2566306807184176-08.jpg
│  │  ├─ draftkings
│  │  │  ├─ battle-royale-app-1697032385453118.jpg
│  │  │  └─ football-season-app-1321092556798997.jpg
│  │  ├─ dunkin
│  │  │  └─ app-linked-breakfast-bundle-preview-3066598337020872.jpg
│  │  ├─ flipkart
│  │  │  ├─ apparel-first-order-2747340085716616.jpg
│  │  │  └─ pet-accessory-first-order-4829636330599991.jpg
│  │  ├─ ford-pro-uk
│  │  │  ├─ e-transit-custom-grant-1446723580690528.jpg
│  │  │  └─ ranger-72-hour-test-drive-1346224535237521.jpg
│  │  ├─ github
│  │  │  ├─ automate-release-notes-1123269653856922.mp4
│  │  │  └─ one-patch-every-repo-1029248403561261.mp4
│  │  ├─ gong-cha-vietnam
│  │  │  └─ mint-series-drinks-preview-1803877917548951.jpg
│  │  ├─ google-pixel
│  │  │  └─ hilight-messaging-feature-preview-1961730711459941.jpg
│  │  ├─ hersheys
│  │  │  ├─ creme-bars-15s-1419606686685883.mp4
│  │  │  └─ creme-bars-6s-1071196952278470.mp4
│  │  ├─ ikea
│  │  │  ├─ free-kit-family-context-1336231831609815.jpg
│  │  │  ├─ wall-anchoring-dresser-1642332730796213.jpg
│  │  │  ├─ wall-anchoring-family-safety-1471885648118788-preview-1642332730796213.jpg
│  │  │  └─ wall-anchoring-general-959169843241535-preview-1881889356124209.jpg
│  │  ├─ jbl
│  │  │  ├─ soundgear-sisters-getaway-1148597707925628.mp4
│  │  │  └─ soundgear-sisters-training-1022795287549995.mp4
│  │  ├─ lindt
│  │  │  └─ christmas-gifts-delivered-1155160400293009.jpg
│  │  ├─ linkedin
│  │  │  ├─ designed-to-work-1117316390974202.jpg
│  │  │  └─ views-without-conversions-1132163459198338.jpg
│  │  ├─ lovable
│  │  │  ├─ tools-that-fit-15s-2671352843267916.mp4
│  │  │  └─ tools-that-fit-35s-1553684446562893.mp4
│  │  ├─ meesho
│  │  │  ├─ first-order-offer-953573607005202.jpg
│  │  │  └─ returning-shopper-offer-1452758810354364.jpg
│  │  ├─ new-balance
│  │  │  └─ holiday-footwear-in-store-29554070647538336.jpg
│  │  ├─ nike
│  │  │  ├─ air-monarch-on-and-off-field-1362780035846833.jpg
│  │  │  └─ air-monarch-work-3422506447952881.jpg
│  │  ├─ nvidia
│  │  │  ├─ ai-factory-build-1713723466935127.jpg
│  │  │  └─ ai-factory-roi-1124811817134233.jpg
│  │  ├─ postman
│  │  │  ├─ api-platform-finserv-guide-4126846444292440.jpg
│  │  │  └─ api-platform-guide-908447204974668.jpg
│  │  ├─ puma
│  │  │  ├─ app-early-access-1829335934289583.jpg
│  │  │  └─ app-exclusive-drops-1080446293931056.jpg
│  │  ├─ ramp
│  │  │  ├─ ai-cost-ownership-2699190287187759.jpg
│  │  │  └─ ai-spend-visibility-29895819873336825.jpg
│  │  ├─ red-bull
│  │  │  ├─ festive-plans-1-1141689365129194.mp4
│  │  │  └─ festive-plans-2-4732549503647523.mp4
│  │  ├─ renault
│  │  │  ├─ discover-kangoo-28046608111677272.jpg
│  │  │  └─ kangoo-electric-test-drive-958576530566999.jpg
│  │  ├─ samsung
│  │  │  ├─ fold8-keep-group-chats-1127073049896464.mp4
│  │  │  └─ fold8-quick-share-2640137879781161.mp4
│  │  ├─ square
│  │  │  ├─ merchant-payment-setup-1430259711995845.jpg
│  │  │  └─ stored-card-invoice-workflow-1035355455972728.jpg
│  │  ├─ starbucks
│  │  │  ├─ payment-and-rewards-1154833236943632.mp4
│  │  │  └─ scheduled-pickup-1094349916323568.mp4
│  │  ├─ stripe
│  │  │  ├─ get-paid-without-code-956203527035969.mp4
│  │  │  └─ share-a-payment-link-1683921193299585.mp4
│  │  └─ target
│  │     ├─ airpods-max-product-still-1136690552479592.jpg
│  │     ├─ airpods-max-sound-waves-3648227128660176.jpg
│  │     ├─ apple-holiday-assortment-1332346628909092.jpg
│  │     └─ apple-watch-series-12-1413050974101019.jpg
│  ├─ outcome_reports.sqlite
│  ├─ output.csv
│  ├─ output_json.md
│  ├─ sample_marketing_requests.csv
│  ├─ sample_output.csv
│  ├─ secondary_reports.sqlite
│  └─ video_segment_metrics.sqlite
├─ problem_statement.md
├─ README.md
└─ SUBMISSION.md

```