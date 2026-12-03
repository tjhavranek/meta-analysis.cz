# Generative AI boosts productivity across the expertise ladder

## FRONTMATTER

Juan P. Aparicio et al.

Affiliations are listed in Online Appendix Section OA8.

## ABSTRACT

Generative AI is improving rapidly, but evidence on whether these advances translate into broad productivity gains across skill levels remains limited. We studied access to 2025–2026 generative AI among 276 researchers, ranging from undergraduates to senior academics, during a seven-hour research assignment spanning economics, political science, psychology, and management. Participants reproduced published results, searched for errors, proposed additional analyses, and wrote referee reports. AI assistance increased successful reproduction, the discovery of verified errors, the production of expert-approved robustness checks, and the quality of referee reports. The gains span computational and written work. The results contrast with our 2024 experiment, in which AI-assisted teams performed similarly to human-only teams on most outcomes [[1](#ref-1)]. The studies differed in participants, team structure, and procedures. Generative AI assistance now appears capable of raising productivity across much of the expertise ladder and across multiple dimensions of scientific work.

## Significance

Generative AI is advancing rapidly, raising the question of whether its productivity benefits now extend broadly across levels of expertise. In a 2025–2026 randomized experiment with researchers ranging from undergraduates to senior academics, AI assistance improved performance across multiple dimensions of scientific work, including reproducing published results, detecting errors, proposing additional analyses, and writing referee reports. Gains appear in both computational and written work. These results contrast with our 2024 experiment, when AI-assisted teams performed similarly to human-only teams on most outcomes [[1](#ref-1)]. The findings show broad benefits across tasks and the expertise ladder. The studies differed in participant composition and used teams and individuals under different procedures, so their contrast does not isolate improvements in AI capability.

## Introduction

Generative AI has improved rapidly, but evidence on its effects on knowledge-worker productivity is necessarily backward-looking. Experiments conducted only a few years ago evaluated substantially less capable models and tools than those available today. This creates an unusual challenge for understanding the economic consequences of AI: conclusions about where AI helps, which tasks it can perform, and which workers benefit most may change on a much shorter timescale than is typical for new technologies [[2](#ref-2)–[4](#ref-4)]. This makes it important to reassess not only whether generative AI can raise productivity, but also how broadly those gains extend across tasks and levels of expertise. In our 2024 AI Replication Games experiment, AI-assisted teams performed similarly to human-only teams on most primary outcomes and performed worse on detecting major coding errors [[1](#ref-1)].

We study two dimensions of expertise: vertical expertise, measured by academic career stage, and horizontal expertise, measured by disciplinary match with the assigned article. Computational work is part of the output we assess, rather than a third dimension of expertise.

Existing experiments provide compelling evidence that generative AI can improve performance in writing, customer support, consulting, and software development [[5](#ref-5)–[8](#ref-8)]. Many of the earliest studies also suggested that the largest gains accrued to less experienced or initially lower-performing workers, raising the possibility that generative AI could compress productivity differences between workers [[5](#ref-5), [6](#ref-6), [9](#ref-9)]. Other evidence points in the opposite direction. AI advice produced more favorable effects among stronger-performing entrepreneurs in Kenya [[10](#ref-10)], while recent experiments show that AI can help professionals perform unfamiliar technical tasks or combine expertise across domains [[11](#ref-11), [12](#ref-12)]. These findings suggest that AI may substitute for some forms of expertise while complementing others [[13](#ref-13)–[16](#ref-16)].

An equally important possibility has received less attention: the distribution of AI’s benefits may itself change rapidly as the technology improves. Capabilities that once provided little advantage in demanding analytical work may become useful as models gain stronger reasoning, coding, file-handling, and tool-use capabilities [[17](#ref-17), [18](#ref-18)]. Coding agents introduced in 2025, for example, made it increasingly possible to delegate not only the generation of code but also file editing, command execution, debugging, and iterative implementation. If technological progress expands the set of tasks on which AI is useful, productivity gains may increasingly reach workers throughout the expertise distribution rather than being concentrated among particular groups.

We study this question in a randomized experiment with 286 participants across economics, management, political science and psychology. Each participant received a published study and its research materials, then had seven hours to complete four tasks. They tried to computationally reproduce a key result, find coding errors in the authors’ code, propose two robustness checks, and write a referee report explaining the article’s strengths, weaknesses, and possible improvements. AI access was randomly assigned. Participants with access could decide when and how to use generative AI alongside standard statistical software and other research tools. The design therefore measures AI assistance across several components of real analytical work, complementing software-engineering benchmarks such as SWE-bench that evaluate language models on resolving issues in existing codebases [[19](#ref-19)].

AI assistance improved performance across this broad set of research activities. Participants with AI were more likely to computationally reproduce the target result, identified more coding errors, proposed more expert-approved robustness checks, and wrote referee reports that received higher evaluations (Tables 1 and 2, Panel A). The gains therefore extend beyond code generation or writing alone. They appear in executing an existing analysis, diagnosing problems, developing new analyses, and communicating an assessment. AI-assisted participants also reached key computational milestones earlier during the seven-hour assignment (Figure 2).

The breadth of these gains is particularly notable when compared with that earlier experiment [[1](#ref-1)]. In the present 2025–2026 experiment, AI-assisted individuals improve on the same core tasks of reproduction, error detection, and robustness analysis, as well as on the newly added referee-report task. Participants, assignments, team structure, and some measurement procedures differ across experiments, so the comparison does not isolate model improvements. The change in the pattern of treatment effects is nevertheless noteworthy (Figure 3; Appendix Figures A1 and A2). In essentially the same class of demanding scientific work where AI assistance provided little measurable benefit in 2024, access now produces broad gains.

We also examine whether AI gains differ across career stages and disciplinary assignments. The computational estimates suggest larger gains for graduate students and senior researchers than for undergraduates (Table 1, Panel B). All six estimated differences are positive, but they are imprecise and their statistical significance varies with how uncertainty is calculated. Differences across disciplinary assignments are also imprecisely estimated (Table 2, Panel B).

Focus-group discussions provide a possible explanation: participants often used AI to implement analyses they had chosen, troubleshoot code, turn their own ideas into written text, or obtain explanations, while retaining responsibility for deciding which suggestions were useful and which should be rejected. This pattern is consistent with observations of programmers using code-generating assistants both to accelerate an established plan and to explore options when the next step is unclear [[20](#ref-20)].

Our findings contribute to a broader literature on technological change and the organization of skilled work [[2](#ref-2)–[4](#ref-4), [21](#ref-21)–[26](#ref-26)]. Much of the debate has focused on whether AI substitutes for expertise and therefore disproportionately benefits less-skilled workers, or complements expertise and amplifies existing advantages. Our results suggest that this framing may be incomplete. As AI capabilities expand, the first-order effect may increasingly be that more workers at many levels of expertise can accomplish more. Whether particular groups gain more remains important, especially for the organization of junior work and training, but it is secondary to a broader shift in the reach of AI assistance. In our current experiment, AI assistance improves output across multiple tasks and much of the expertise ladder.

## Procedures

We conducted five AI Replication Games: a pilot in Ottawa, Canada, in fall 2025, followed by events in Toronto, Canada, and Cambridge and London, United Kingdom, in spring 2026. London hosted separate events at University College London and King’s College London. The analyzed sample contains 286 participants: 37 undergraduates, 117 master’s or PhD students, and 132 professors or doctorate-holding researchers, including postdoctoral researchers. Participants came from economics, political science, psychology, and management and were randomly assigned one of 20 published empirical studies from these fields. Each participant received the article and its replication materials and worked individually for up to seven hours. We used individual work rather than teams to study individual-level characteristics. This rationale was stated during the May 1 orientation. Individual assignment lets us compare AI effects across academic ranks without combining several participants in one team.

Figure 1 traces analyzed submissions from each event into the primary sample and its treatment and article-assignment groups. Event registration counts are shown for context.

The experiment varied two dimensions of the working environment. First, we randomly assigned participants to work either with or without generative AI. The AI-assisted group received ChatGPT Plus access and could also use other generative AI tools. The protocol specified randomization of AI access within event and academic tier; the available implementation record is described in OA7. Second, for graduate students and senior researchers, the protocol also assigned articles either within or outside the participant’s self-reported discipline. Unsupported entries in Toronto were assigned outside field (see Materials and Methods and Online Appendix Section OA7). An economist, for example, could receive an economics article or an article from political science, psychology, or management. Under the design rule, all undergraduates were assigned a study within their own discipline. The randomized within- versus outside-discipline comparison therefore covers graduate students and senior researchers. The design therefore lets us separately examine whether AI assistance raises output across career stages and whether its usefulness depends on prior disciplinary expertise.

Each participant completed four tasks. They first attempted to computationally reproduce a designated result from the assigned study. They searched the authors’ code and data for coding errors, proposed up to two robustness checks, and wrote a referee report assessing the article’s strengths, weaknesses, and possible improvements. These tasks span several forms of scientific work: executing an existing analysis, diagnosing problems, developing new analyses, and evaluating and communicating a scientific argument. Participants were instructed to begin with reproduction, but performance on the tasks was assessed separately. Failing to reproduce the target result, for example, did not prevent a participant from identifying an error, proposing a useful robustness check, or writing a strong referee report.

The Institute for Replication recruited participants primarily through its mailing list of previous event participants, supplemented by its event webpage and posts on Bluesky and X; participant characteristics are reported in Appendix Table A2. Participation was voluntary and carried no performance-based compensation. Participants were offered co-authorship on the paper independently of assignment or success. A common orientation introduced the tasks and reporting requirements, and a standardized workbook recorded the resulting work (Online Appendix).

The analysis includes 286 participants: 146 in the AI-assisted group and 140 in the human-only group. AI-assisted participants received provisioned ChatGPT Plus access and could decide when and how to use generative AI alongside the other tools available to them. They could read the article themselves, inspect the code and data, run statistical software locally, ask AI for assistance, evaluate its responses, and decide what ultimately entered their submission. Such evaluation can require substantial effort: an early Copilot usability study documented obstacles to interpreting generated code, adapting it, and diagnosing its faults [[27](#ref-27)]. Human-only participants had access to the same ordinary research materials, documentation, and statistical software but pledged not to use generative AI.

Exit-survey responses are consistent with the analyzed treatment conditions. All 140 analyzed human-only respondents identified their condition as human without AI. We matched responses for 143 of the 146 AI-assisted participants; all reported using an AI tool. Of these, 116 reported using ChatGPT, 44 of whom also reported using another tool. The remaining 27 reported using other tools but not ChatGPT. The intervention therefore measures access to AI assistance in practice rather than the effect of one fixed model.

We organize the experiment into two overlapping studies of expertise. The vertical study examines career stage among participants working within their own discipline: undergraduates, graduate students, and professors or other doctorate-holding researchers. The undergraduates had already spent several years studying their discipline and therefore represent an early stage of professional formation rather than complete novices. The horizontal study asks whether AI assistance works differently when graduate and senior researchers are assigned a study inside versus outside their own discipline. Because undergraduates were always assigned within field, they do not enter this second comparison.

ALT 1. Flow diagram tracing 286 submissions across five events. Ten went to the excluded group. The 276 retained submissions split into 142 AI-assisted and 134 human-only submissions, each with within-field and outside-field branches.
FIGURE 1. Participant flow by event. Bands follow all 286 analyzed submissions from their recorded event into the primary sample and its treatment and article-assignment groups. Registration counts are person-event records after removing two same-event duplicate responses; they provide context rather than an attendance or attrition denominator. The primary sample excludes ten Toronto reports linked to deterministic outside-field assignments. Allocation preceded the research session; groups on the right describe retained participants rather than a later randomization. The vertical and horizontal samples overlap, and individual models impose further outcome and fixed-effect requirements.

This design differs from our earlier AI Replication Games experiment [[1](#ref-1)]. In 2024, the experiment used within-field teams randomized among human-only, AI-assisted, and AI-led conditions. Our cross-study comparison uses the human-only and AI-assisted conditions. The Online Appendix documents the designs and measurement differences.

Finally, four recorded focus groups from the Ottawa pilot event provide qualitative evidence on how participants actually worked with or without AI. The discussions included participants from both treatment conditions and both within- and outside-discipline assignments. We use these accounts to illuminate choices that final submissions cannot reveal, including how participants delegated implementation, sought explanations, evaluated AI suggestions, and decided what to retain or reject.

### Four tasks and seven measures

We measure productive output using the seven outcomes outlined below, drawn from four tasks. Participants were asked to computationally reproduce a main result, detect coding errors or data irregularities, design and implement robustness checks, and write an evaluation of the study. Together, these tasks capture several components of empirical research work. We distinguish outcomes related primarily to computational work from those related to analytical proposals and written assessment, while recognizing that the activities overlap: for example, developing and implementing a robustness check can itself require substantial coding.

#### 1. Computational reproducibility

Here computational reproducibility means obtaining consistent results using the same data and computational procedures as the published analysis [[28](#ref-28)]. Participants first attempted to computationally reproduce a designated result from the assigned article using the authors’ replication materials. They reported whether their output matched the designated numerical result or figure. This task captures completion of an existing analysis and does not require identifying a problem in it. The binary outcome records participant-reported reproduction.

#### 2. Detect coding errors or data irregularities

Participants inspected the supplied code and materials for coding errors and data irregularities, recorded candidate errors, and explained the evidence for each claim. Reviewers assessed those claims against the code, data, and output. Only accepted claims enter the discovery counts; unsupported claims do not.

Four reviewers (lead authors: JPAp, DVa, DMi and LFi) classified accepted errors as minor or major according to their potential importance for the study’s results. A major error was one judged capable of affecting the sign, statistical significance, or substantive interpretation of a result. This task therefore yields two outcomes: the number of accepted minor errors and the number of accepted major errors identified by each participant.

For each participant, counts sum accepted error records within each severity category. If multiple accepted records concern the same underlying defect, each contributes to the main count; the supplementary distinct-defect analysis counts that defect once within participant and severity. The measures capture successful diagnosis rather than the number of suspicions raised or the amount of code inspected. In supplementary analyses, we also examine claims that reviewers rejected and known error groups that participants failed to identify, helping distinguish successful error detection from simply submitting more candidate errors.

#### 3. Propose and implement robustness checks

Participants next proposed up to two robustness checks intended to assess whether the study’s conclusions survived reasonable sensitivity analysis. Examples include using an alternative set of control variables or measuring a variable differently. Participants described the motivation for each proposal, the analytical change, and any numerical results.

Designated expert graders evaluated proposals and reports about studies in their own field against the published study and explicit criteria (Materials and Methods). An approved proposal had to satisfy all four criteria: a clear motivation, a test not already performed in the paper, feasible implementation, and relevance to the empirical strategy. Approval thus means that an expert grader in the same field judged the proposed analysis useful and sufficiently specified. Approval reflects the grader’s assessment of the proposal’s quality and relevance; the test need not overturn the original result.

We record whether participants produced two approved proposals and whether both included numerical results. The second measure captures numerical reporting, not independently verified implementation or correctness. The Online Appendix also reports results using a threshold of at least one approved proposal.

#### 4. Write a report

Finally, participants wrote a report akin to a referee report. They were asked to explain the study’s contribution, identify weaknesses in its argument or evidence, and recommend improvements. The task therefore required more than summarizing the article: reports had to connect its assessment to the study’s actual analysis and provide recommendations that an author could act on.

The same twenty designated expert graders assigned each report an overall score from zero to five and separately evaluated summary accuracy, placement in the literature, diagnosis of weaknesses, actionable recommendations, and clarity. We use two main outcomes: the overall score and an indicator for whether every component received a score of at least three, which we call an appropriate report. Requiring all components to meet this threshold prevents strong presentation alone from compensating for weak substantive evaluation, while the overall score provides a complementary holistic assessment.

The four tasks are related but not interchangeable. Finding an error may motivate a robustness check, and a robustness check may become part of the report. Measuring each product separately allows us to observe how AI assistance affects different contributions made by the same researcher.

We retain all outcomes in their original units. This keeps the treatment effects directly interpretable for each type of output without imposing a common scale on reproduction success, error discoveries, robustness proposals, and expert assessments.

## Results

We examine average output gains first, then ask who gains more. Table 1 presents the vertical study of academic rank, using 202 within-field participants after omitting one singleton fixed-effect observation. The two robustness-proposal models retain 201 because one participant’s underlying robustness submission is unavailable. Table 2 presents the horizontal study of disciplinary match, using 239 graduate and senior researchers; undergraduates were eligible only for within-field assignment. In each table, Panel A estimates a common AI effect, while Panel B allows gains to differ across expertise groups. Both tables retain all main outcomes in their original units.

The common AI effects in Panel A are positive for all seven outcomes and statistically significant at the 5% level under the primary heteroskedasticity-robust inference. Paper-clustered sensitivity checks do not detect the within-discipline reproduction, minor-error, and major-error effects at that level. Under event clustering, reproduction, minor errors, and major errors do not meet the 5% threshold (Online Appendix Tables S20 and S21).

### AI assistance raises productivity in technical execution and diagnosis

AI assistance improved performance on both computational reproduction and error detection. In the within-discipline sample, access to AI increased the probability of successfully reproducing the assigned result by 13.8 percentage points. Across both treatment arms, 70.8% of participants in this sample reproduced the focal result, so assistance increased completion even when successful reproduction was already relatively common.

TABLE 1. Vertical study: AI access and academic rank.
|  | Computational work | Proposals and reports |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  | (1) Reproduction (pp) | (2) Minor errors (count) | (3) Major errors (count) | (4) Approved proposals ≥ 2 (pp) | (5) Approved + numerical result ≥ 2 (pp) | (6) Appropriate report (pp) | (7) Overall score (0–5) |
| A. Without interactions |
| AI-assisted | 13.8^{∗∗} | 0.55^{∗∗∗} | 0.14^{∗∗} | 16.4^{∗∗∗} | 13.2^{∗∗} | 18.9^{∗∗∗} | 0.91^{∗∗∗} |
|  | (5.6) | (0.21) | (0.07) | (5.3) | (5.2) | (5.1) | (0.22) |
| Graduate | 23.7^{∗∗} | 0.27 | 0.11 | 12.5 | 9.0 | −4.6 | 0.83^{∗∗∗} |
|  | (9.3) | (0.24) | (0.08) | (7.7) | (7.4) | (7.5) | (0.30) |
| Professor/researcher | 23.5^{∗∗} | 0.00 | 0.20^{∗∗} | 17.0^{∗∗} | 14.7^{∗} | −1.4 | 0.84^{∗∗∗} |
|  | (9.4) | (0.21) | (0.08) | (7.6) | (7.6) | (8.1) | (0.31) |
| Sample mean | 70.8 | 0.500 | 0.109 | 22.4 | 19.9 | 18.3 | 2.50 |
| Control-group mean | 64.3 | 0.265 | 0.051 | 15.3 | 14.3 | 10.2 | 2.08 |
| Observations | 202 | 202 | 202 | 201 | 201 | 202 | 202 |
| B. With interactions |
| AI-assisted | −7.1 | 0.11 | −0.05 | 23.4^{∗∗} | 20.9^{∗∗} | 19.3 | 0.76 |
|  | (15.9) | (0.35) | (0.09) | (10.3) | (9.8) | (12.9) | (0.53) |
| Graduate | 9.1 | −0.14 | 0.00 | 16.1^{∗} | 11.9 | −4.5 | 0.78^{∗} |
|  | (12.9) | (0.31) | (0.06) | (8.6) | (8.0) | (9.8) | (0.46) |
| Professor/researcher | 9.8 | −0.18 | 0.06 | 22.9^{∗∗∗} | 22.3^{∗∗∗} | −0.9 | 0.69 |
|  | (12.9) | (0.29) | (0.08) | (8.3) | (8.2) | (10.7) | (0.46) |
| AI × graduate | 25.6 | 0.74 | 0.19 | −6.1 | −4.6 | −0.1 | 0.07 |
|  | (17.3) | (0.55) | (0.13) | (13.3) | (12.6) | (14.5) | (0.62) |
| AI × professor/researcher | 25.4 | 0.31 | 0.28^{∗} | −11.2 | −14.5 | −1.0 | 0.29 |
|  | (18.2) | (0.42) | (0.16) | (14.0) | (13.5) | (15.8) | (0.62) |
| Sample mean | 70.8 | 0.500 | 0.109 | 22.4 | 19.9 | 18.3 | 2.50 |
| Control-group mean | 64.3 | 0.265 | 0.051 | 15.3 | 14.3 | 10.2 | 2.08 |
| Observations | 202 | 202 | 202 | 201 | 201 | 202 | 202 |
Notes: OLS; robust standard errors in parentheses. Binary coefficients are percentage points (pp), and their sample and control-group means are percentages; counts and scores retain their original units. Means use each column’s estimation sample. All models include event, paper, and participant-discipline fixed effects. Both panels use within-discipline assignments and separate graduate and professor/researcher indicators, with undergraduates as the reference. Graduates include master’s and doctoral students; senior researchers are professors or doctorate-holding researchers. Panel A estimates a common AI effect. In Panel B, the AI row gives the undergraduate gain; adding the relevant interaction gives that career group’s gain. Noninteracted academic-rank rows in Panel B describe human-only differences relative to undergraduates. Estimation counts reflect the fixed-effect and outcome requirements in each column. Online Appendix Table S23 gives each outcome’s subgroup-by-arm counts. Stars denote unadjusted ∗ 𝑝 < 0.10, ∗∗ 𝑝 < 0.05, ∗∗∗ 𝑝 < 0.01.

AI-assisted participants also identified more verified coding errors. On average, assistance increased the number of accepted minor errors by 0.55 and major errors by 0.14 per participant. These measures include only error claims that were subsequently verified against the original code, data, and output. Major errors were uncommon: at least one accepted major error was identified in 13 of the 202 within-discipline reports. Taken together, the results show that AI improved both the execution of a script and the diagnosis of problems within it.

### Gains extend to analytical proposals and written work

The productivity gains were not confined to computational tasks. AI assistance also improved participants’ ability to propose additional analyses and evaluate the assigned article. In the within-discipline sample, access to AI increased the probability of proposing two expert-approved robustness checks by 16.4 percentage points. The probability of producing two approved checks with numerical results increased by 13.2 percentage points. The latter outcome combines expert approval with numerical reporting; it does not independently verify that the proposed analysis was implemented correctly.

These results are not specific to the relatively demanding threshold of two approved proposals. In the supplementary complete-sample within-discipline models, AI increased the probability of producing at least one approved robustness check by 21.9 percentage points and at least one approved check with numerical results by 17.1 percentage points (Online Appendix Table S28). AI assistance therefore increased both the probability of producing some useful additional analysis and the probability of reaching the more demanding two-proposal threshold.

Participants with AI access also produced reports that received higher ratings from human experts. The average overall score increased by 0.91 points on the zero-to-five scale, while the probability of producing an appropriate report increased by 18.9 percentage points. An appropriate report had to meet the minimum standard on every assessed dimension, including diagnosis of weaknesses and actionable recommendations as well as clarity.

The same broad pattern appears in the sample used to study disciplinary match. Among retained graduate and senior researchers assigned within or outside their field, AI increased successful reproduction by 20.4 percentage points and raised the average referee-report score by 0.93 points. The estimated gains on the other five outcomes are also statistically significant using our main method of calculating uncertainty. Because the vertical and horizontal studies share participants, these are not independent replications of the treatment effect. Rather, they show that the broad productivity gains remain visible in the samples used to examine both dimensions of expertise.

### AI gains across career stages

We next ask whether the gains from AI differ across career stages. Table 1, Panel B, compares graduate students and senior researchers separately with undergraduates, restricting attention to participants working within their own discipline. Each interaction measures whether AI changes the performance gap between the indicated group and undergraduates relative to the gap observed without AI.

The computational outcomes suggest larger AI gains for graduate students and senior researchers than for undergraduates. All six estimated differences are positive. For reproduction, the estimated AI gain is 25.6 percentage points larger for graduate students and 25.4 points larger for senior researchers. The estimates for minor- and major-error discoveries point in the same direction. This is a suggestive pattern.

These differences are imprecisely estimated. None of the six computational comparisons meets the 5% significance threshold using our main method of calculating uncertainty. Both reproduction comparisons do meet that threshold when uncertainty is calculated allowing outcomes from the same article to be related (Online Appendix Table S20). Statistical significance therefore depends on how uncertainty is calculated. The undergraduate reproduction effect is itself imprecise (Online Appendix Table S2).

For robustness proposals and referee reports, estimated differences across career stages vary in sign. The supplementary analysis of prior coding experience is separate from the two expertise comparisons. The AI-by-coding-years interactions in the supplementary complete-sample models are negative for approved and qualifying proposals, while computational outcomes show no consistent relationship (Online Appendix Table S8, Panels D–F). Panels A–C instead report additive coding-year associations. Online Appendix Table S2 reports AI gains for each academic tier. Table S6 directly compares graduate and senior researchers. The direction and precision of the differences vary across tasks.

The reproduction interactions are also consistently positive when individual papers or events are omitted. The corresponding interactions for error counts are less stable, particularly in more restrictive samples, and some change sign. Appendix Figure A3 reports the full set of component-level estimates across the defined specification families, both including and excluding master’s students. Online Appendix Section OA3 provides the corresponding model definitions and participant-influence checks.

### Imprecise differences across field assignments

The horizontal study asks whether AI gains differ between assignments inside and outside a researcher’s discipline. Table 2, Panel B, restricts attention to graduate and senior researchers, who were eligible for both. The interaction gives the additional gain outside field. These estimates vary in sign and are imprecise. They show no consistent directional pattern.

The uncertainty leaves room for differences in either direction, so these estimates should not be read as showing equal gains inside and outside field. This comparison concerns horizontal expertise across specializations. It complements the vertical comparison of career stages.

The focus groups help clarify what “outside field” means in practice. Participants working on studies from another discipline sometimes encountered unfamiliar substantive questions while still recognizing familiar statistical methods, coding structures, or empirical techniques. One outside-field participant described little need for AI to bridge the disciplinary boundary, whereas others reported using AI to better understand the article or to help develop the report. Disciplinary match therefore captures only one dimension of familiarity with the assigned work: researchers may lack substantive expertise in a field while still bringing transferable methodological or technical knowledge to the task.

### Computational progress during the assignment

The timing records show both whether participants reached computational milestones and when they reached them. Figure 2 follows three milestones: successful reproduction, the first verified coding error of either severity, and the first verified major coding error. For the major-error milestone, eligibility requires an article with an accepted major error in the pooled adjudication record and usable timing, not a participant’s own prior discovery. By the end of the day, 18 of 90 eligible AI-assisted participants had found a major error, compared with 6 of 80 human-only participants. The curves also show earlier progress in reproduction and finding an error of either severity. Each milestone has its own eligible sample, as reported in the figure.

We summarize timing by using the recorded milestone time for participants who reach it and 420 minutes for those who do not. In the unadjusted comparisons, AI assistance lowers this measure by 56.5 minutes for reproduction, 47.0 minutes for the first verified error, and 30.6 minutes for the first verified major error. The adjusted comparisons have the same direction (Appendix Table A1). These differences combine earlier progress with a greater likelihood of reaching the milestone; they are not estimates of labor time saved.

In the supplementary complete-sample timing analysis, all three estimates retain their direction when individual papers or events are omitted, although their precision varies (Online Appendix Table S29).

Because article eligibility is determined from discoveries adjudicated after the assignment, the error curves describe a selected comparison. In the complete-sample appendix analysis, removing the article-opportunity restriction preserves the direction of the timing effects (Online Appendix Table S31), without establishing that articles with no accepted discovery contain no errors.

TABLE 2. Horizontal study: AI access and disciplinary match.
|  | Computational work | Proposals and reports |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  | (1) Reproduction (pp) | (2) Minor errors (count) | (3) Major errors (count) | (4) Approved proposals ≥ 2 (pp) | (5) Approved + numerical result ≥ 2 (pp) | (6) Appropriate report (pp) | (7) Overall score (0–5) |
| A. Without interactions |
| AI-assisted | 20.4^{∗∗∗} | 0.57^{∗∗∗} | 0.18^{∗∗} | 14.2^{∗∗} | 14.7^{∗∗∗} | 19.2^{∗∗∗} | 0.93^{∗∗∗} |
|  | (5.0) | (0.19) | (0.07) | (5.8) | (5.5) | (4.7) | (0.20) |
| Outside discipline | −7.6 | −0.30^{∗} | −0.03 | 4.0 | −0.8 | −8.7 | 0.04 |
|  | (7.9) | (0.18) | (0.15) | (8.2) | (8.4) | (7.0) | (0.31) |
| Sample mean | 76.6 | 0.423 | 0.176 | 26.9 | 23.1 | 17.2 | 2.65 |
| Control-group mean | 66.9 | 0.195 | 0.068 | 20.3 | 16.1 | 9.3 | 2.23 |
| Observations | 239 | 239 | 239 | 238 | 238 | 239 | 239 |
| B. With interactions |
| AI-assisted | 18.7^{∗∗∗} | 0.68^{∗∗∗} | 0.17^{∗∗} | 14.3^{∗∗} | 11.3^{∗} | 19.7^{∗∗∗} | 0.97^{∗∗∗} |
|  | (5.7) | (0.26) | (0.09) | (6.5) | (6.3) | (5.7) | (0.24) |
| Outside discipline | −10.4 | −0.13 | −0.04 | 4.3 | −6.4 | −7.9 | 0.11 |
|  | (9.3) | (0.20) | (0.12) | (9.5) | (9.1) | (8.2) | (0.38) |
| AI × outside discipline | 6.3 | −0.39 | 0.02 | −0.6 | 12.5 | −1.7 | −0.15 |
|  | (11.3) | (0.32) | (0.22) | (12.9) | (12.5) | (10.1) | (0.42) |
| Sample mean | 76.6 | 0.423 | 0.176 | 26.9 | 23.1 | 17.2 | 2.65 |
| Control-group mean | 66.9 | 0.195 | 0.068 | 20.3 | 16.1 | 9.3 | 2.23 |
| Observations | 239 | 239 | 239 | 238 | 238 | 239 | 239 |
Notes: OLS; robust standard errors in parentheses. Binary coefficients are percentage points (pp), and their sample and control-group means are percentages; counts and scores retain their original units. Means use each column’s estimation sample. All models include event, paper, and participant-discipline fixed effects. Both panels include graduate and senior researchers assigned within or outside their discipline, controlling for rank, coding years, a missing-coding-experience indicator, and prior GPT familiarity. Panel A estimates a common AI effect. In Panel B, the AI row gives the within-field gain; adding the interaction gives the outside-field gain. The outside-discipline row in Panel B describes the human-only gap. The sample contains 166 within-field and 73 outside-field graduate and senior researchers. Columns 4–5 omit one participant whose robustness submission is unavailable. Online Appendix Table S23 gives each outcome’s subgroup-by-arm counts. Stars denote unadjusted ∗ 𝑝 < 0.10, ∗∗ 𝑝 < 0.05, ∗∗∗ 𝑝 < 0.01.

### Comparison to 2024 AI games

Our results differ from the first AI Replication Games experiment [[1](#ref-1)]. In the 2024 events, AI-assisted teams performed similarly to human-only teams on most primary outcomes and found fewer major errors. Here, assisted participants improve across all outcomes, including the new set of report outcomes. The contrast therefore extends beyond the referee-report task that we added. Both experiments used published studies and a seven-hour window. Participants in the earlier experiment worked in teams on reproduction, error finding, and robustness proposals; the current experiment studies individuals and adds referee reports and randomized outside-field assignments for graduate and senior researchers. Some articles used in the 2024 events had coding errors known to the organizers before the events; we report no prior knowledge of errors in the articles used in the 2025–2026 events. Proposal grading and implementation measures also differ (Online Appendix Section OA2).

We compare study-specific treatment effects in Figure 3. Teams, individuals, and procedures differ across studies, so this comparison does not isolate changes in AI capability. This figure compares AI-assisted and human-only reproduction progress after accounting for papers, events, and participant composition within each study. The curves give the AI-minus-human difference in reproduction probability at each minute; the area under each curve, converting percentage points to proportions, gives the reduction in restricted time without completion over the seven-hour window. In the current within-field sample, AI reduces time without completion by about 50 minutes over the seven-hour window, assigning the full 420 minutes to noncompleters. This combines earlier completion with a greater chance of completing. The estimated AI–human gap is larger without undergraduates (Appendix Figure A4). In the earlier 2024 experiment, AI assistance did not clearly reduce restricted time without completion. AI assistance’s advantage now persists through much of the day.

Several explanations are plausible. First, the two studies differ along several dimensions, including whether participants worked in teams or individually (Online Appendix Section OA2).

The available tools changed as well. Coding agents released in 2025 broadened opportunities to delegate file editing, command execution, and iterative work [[29](#ref-29), [30](#ref-30)]. While the 2024 experiment already allowed file uploads, Python execution, and internet access, changes in models and tools are plausible contributors to the improved performance of the AI-assistance treatment arm. Neither experiment, however, isolates the contribution of a particular capability or interface.

ALT 2. Three cumulative step charts track reproduction, first verified error, and first major error over seven hours. The blue AI-assisted line finishes above the gray human-only line in every panel.
FIGURE 2. Computational progress during the seven-hour assignment. Share of eligible participants reaching each milestone over time. The reproduction, any-error, and major-error panels include 272, 247, and 170 participants, respectively; OA5 details the exclusions. Blue solid lines identify AI assistance; grey solid lines identify human-only work. Labels show completions or discoveries divided by the eligible sample in each arm. These milestone-specific samples differ from the within-field and graduate/senior samples in Tables 1 and 2, and success in one panel is not required for another. A verified error is a claim accepted by the error reviewers; the middle panel includes minor and major errors, and the right panel includes major errors only. Labels show discoveries or completions relative to each sample size. Error samples require a paper with at least one accepted error of the relevant severity in the pooled adjudication record, plus usable timing records. Participants who do not reach the milestone remain in the sample through 420 minutes. The curves describe the eligible primary samples after the Toronto restriction. Complete-sample curves appear in Online Appendix Figure S5. Appendix Table A1 reports timing estimates, Online Appendix Table S29 checks individual paper and event exclusions, and Online Appendix Figure S4 separates field assignments.

Tools and the people using them can improve together [[31](#ref-31)]. In a retrospective discussion of the earlier experiment, one participant described both greater personal skill with AI and a more capable model [[1](#ref-1)]. The current debriefs likewise describe participants choosing what to delegate, providing context, and revising requests after inspecting the output. These accounts suggest that useful assistance depends on how people organize work around the available technology [[20](#ref-20)]. The experiments measure assistance in successive working environments; they do not separate technological progress, user learning, and changes in unaided performance. Online Appendix Section OA6 documents the source accounts. Habitual AI use could also contribute to lower unaided performance, a possibility these experiments do not test.

### Focus groups reveal the work around AI assistance

The Ottawa pilot debriefs provide a closer view of how participants incorporated AI into their work. They do not establish how common particular views were. Instead, they illustrate where AI entered the research workflow: implementing participant-chosen analyses, troubleshooting technical problems, evaluating candidate errors, developing written assessments, and filling gaps in knowledge. Appendix Table A3 provides more detail on the sessions and timestamps.

Several accounts describe selective delegation rather than wholesale transfer of the task to AI. One participant chose a robustness check, supplied the relevant data and existing code, and asked AI to write and revise the implementation until the code ran. Another received an AI-suggested check but did not implement it. This distinction echoes an account from our earlier experiment, in which an AI-assisted participant described receiving generic robustness suggestions and returning to the paper to develop the actual checks. Across these examples, AI could help translate an analytical decision into executable work, but deciding what analysis was useful remained a separate step.

AI was also used to overcome concrete technical obstacles. One participant reported that code failed because required software packages were missing; AI identified the dependencies and supplied installation commands. Another viewed similar installation advice as excessive for a simple request, while a third found AI more useful when presented with a specific error message than when asked broadly to search for errors. These accounts suggest that assistance was often most useful when participants could formulate a well-defined problem for the tool.

Verification remained distinct from generation. Participants described checking suspected errors against the original code and rejecting AI suggestions that did not survive their own inspection. One participant spent substantial time investigating suggestions that were ultimately discarded, leaving less time for robustness analysis. AI could therefore expand the set of candidate problems a researcher considered without eliminating the need to determine whether a problem was real. The path from an AI response to a submitted finding continued to involve human judgment.

ALT 3. Line chart with confidence bands showing the adjusted AI advantage in reproduction over seven hours. The 2025 to 2026 line stays above the 2024 line for most of the day. A dotted line shows the current sample excluding undergraduates.
FIGURE 3. The AI advantage across the workday. Lines show adjusted differences in the probability of reproducing the assigned result by each elapsed minute, comparing AI-assisted with human-only participants. Separate regressions include paper and event fixed effects. The 2024 sample contains 68 teams and controls for team size, maximum and minimum academic position, and attendance. The current sample contains 200 within-field individuals with usable timing records and controls for academic rank. Shading gives pointwise 95% robust confidence intervals, not a simultaneous band. The dotted line excludes the 37 undergraduates, leaving 163 participants; its interval is omitted for readability. The timing sample differs from the 202-observation main-regression sample because it requires usable timing records. Its direct dummy-variable regressions retain 200 eligible individuals; Appendix Table A1 removes one singleton fixed-effect observation and retains 199. Noncompletion contributes 420 minutes to the restricted-time summary. Appendix Figures A1 and A2 report observed progress and final-output comparisons.

The same pattern appeared in writing. One outside-field participant performed familiar computational work without AI but used it to turn personal notes into referee-report prose. Others described using AI to restructure ideas they already knew how to express substantively, then revising generated language when it did not preserve the intended meaning. By contrast, another participant found that an AI-generated report merely summarized the article without identifying useful criticisms or recommendations. This distinction mirrors our outcome measures: clearer prose can improve communication, but a strong report also requires diagnosis and actionable recommendations.

Participants also used AI to compensate for gaps in familiarity. A self-described earlier-stage student sought explanations of methodological concepts and help evaluating a proposed robustness check, while an outside-field participant asked why an unfamiliar article used particular methods. AI assistance therefore entered both the application of existing expertise and the acquisition of information that participants lacked.

Human-only participants, meanwhile, were not necessarily working without assistance of any kind. One described disabling an AI coding assistant embedded in an editor, while others sought help from the internet. The comparison condition therefore reflects conventional access to documentation, whereas the treatment added an immediately available source of implementation, explanation, and feedback.

Taken together, the debriefs portray AI less as a substitute for the researcher than as an additional layer in the workflow. Participants could delegate execution, troubleshooting, explanation, or drafting, but they still had to decide what to ask, determine whether an answer was useful, and choose what ultimately entered their analysis or report. These accounts do not identify the mechanism behind the treatment effects, but they illustrate how broad productivity gains can arise while researcher expertise and judgment remain consequential.

## Discussion

Generative AI assistance increased what participants accomplished during a common working day across several dimensions of scientific work. The breadth of the effects is especially notable in light of our 2024 experiment, in which AI-assisted teams performed similarly to human-only teams on most outcomes. The two experiments differ in participants, articles, team structure, and available tools, so the contrast cannot be attributed to model progress alone. Nevertheless, in a closely related class of demanding analytical tasks, AI assistance now contributes to substantially more of the work.

AI assistance also changed participants’ experience of the work. Assisted participants reported greater enjoyment of the event and each task, and rated their expected performance more highly. Coding and proposing robustness checks showed the largest enjoyment differences, about 20 points each on a 0–100 scale. These responses cover the four spring events and complement the measured output gains: participants accomplished more and experienced the work more positively (Online Appendix Table S35).

The results also speak to who benefits most from generative AI. Several early experiments in writing, customer support, and consulting found larger gains among workers with lower initial performance or less experience [[5](#ref-5)–[7](#ref-7)]. Other evidence points to complementarity with stronger prior performance or expertise [[10](#ref-10), [32](#ref-32)]. Our computational estimates provide suggestive evidence of larger gains for graduate and senior researchers, with substantial uncertainty about the size of those differences. Estimated differences in proposals and reports vary in sign. The possibility that AI reduces inequality also depends on which tasks are automated and which workers benefit [[33](#ref-33)]. Broad gains do not by themselves imply convergence.

AI gains can depend on both the skill measure and the task. In taxi customer search, predictive route guidance benefited lower-skilled drivers [[34](#ref-34)]. Our two expertise dimensions capture academic career stage and disciplinary match. The OECD review likewise emphasizes variation by experience and task [[35](#ref-35)]. These comparisons do not imply a universal expertise gradient.

In patent law, Autor et al. [[36](#ref-36)] distinguish assisted drafting from later unassisted judgment. Drafting gains had larger point estimates among junior lawyers, whereas subsequent unassisted gains accrued to seniors. Our single-session experiment measures assisted research performance and does not identify lasting skill acquisition.

Even within computational work, existing evidence does not imply a universal relationship between AI and expertise [[37](#ref-37)]. AI has accelerated bounded programming tasks and increased output among professional developers, whereas experienced open-source developers working on familiar repositories were slower with early-2025 tools [[8](#ref-8), [38](#ref-38), [39](#ref-39)]. Our assignment combines several activities that are difficult to separate: understanding an empirical study, navigating an existing codebase, executing and modifying analyses, and deciding whether a suspected problem is substantively important. Our estimates therefore capture the net effect of AI assistance on this bundle of work and cannot attribute the gains to any one activity.

The focus groups help illustrate how those activities interacted with AI assistance. Participants often delegated implementation, troubleshooting, explanation, or drafting while retaining control over what to pursue and what to accept. A participant could choose a robustness check and use AI to implement it, or arrive with an assessment and use AI to express it more clearly. At the same time, participants rejected proposed errors, discarded unhelpful suggestions, and described generated referee reports that summarized an article without offering useful criticism. AI could therefore reduce the cost of turning an idea into code or prose without eliminating the need to decide whether the resulting work was useful [[40](#ref-40)].

The supplementary complete-sample error-claim analysis distinguishes missed known error groups from unsupported claims. For within-field graduate and senior researchers, AI-assisted participants missed about three-quarters of an error group fewer per participant in the horizontal interacted model. The estimate is distinguishable from zero, while the unsupported-claim estimate is small and imprecise (Online Appendix Table S24). This supports better coverage of known errors, but does not establish unchanged false-positive reporting. Errors unknown to the reviewers remain outside this measure.

Automation substitutes AI for human task performance; augmentation combines their work. A task-allocation framework distinguishes these roles according to human–AI complementarity [[41](#ref-41)]. Our accounts describe both delegation and assisted judgment, but do not identify their separate causal effects.

This distinction between generation, validation, and evaluation is consistent with a broader literature on human–AI complementarity. Generating a candidate answer, checking its validity, and judging its scientific usefulness are separate steps; our debriefs illustrate these steps but do not measure validation accuracy. Strong AI performance does not automatically translate into strong combined human–AI performance [[42](#ref-42)–[45](#ref-45)], and evaluating an AI response can itself require knowledge and effort [[46](#ref-46)–[49](#ref-49)]. Our qualitative evidence does not identify a causal mechanism, and cannot be reliably linked to career stage or individual outcomes. Participants also used AI to learn unfamiliar concepts and methods, showing that assistance can help acquire missing knowledge as well as apply existing expertise.

These findings raise questions about how junior work and training may change as AI becomes more capable. Tasks traditionally assigned to junior researchers often serve two purposes: they contribute to production and they provide opportunities to acquire skills. If AI reduces the cost of execution for experienced workers, the productive role of tasks such as executing code, troubleshooting, and drafting reports may change even when their training value remains [[50](#ref-50)–[53](#ref-53)]. Our experiment does not measure hiring, wages, career progression, or learning over time. It therefore motivates studying how entry-level work and training adapt rather than predicting a particular labor-market response.

Several limitations qualify the results. The experiment covers a single seven-hour assignment among volunteers in four academic disciplines. We measure completed and assessed output within that window, not output per hour of effort, monetary returns, repeated use, later learning, or the downstream scientific value of the work. Finally, the comparison with our 2024 experiment is informative but not longitudinal: participants, papers, team structure, and some measurement procedures differ across studies.

Within these limits, the main result is broad. Generative AI in our 2025–2026 experiment improves performance across several components of demanding analytical work and across much of the expertise ladder. As the technology changes, understanding its productivity effects will therefore require tracking not only whether AI works, but also how the range of tasks and workers for which it is useful continues to expand.

## Materials and Methods

### Participants, assignment, and analysis samples

The study received ethics approval from the University of Ottawa (file H-09-25-12041). The experiment compares AI-assisted and human-only work across academic ranks and fields. Participants completed the same four tasks described above during a seven-hour session. The pre-analysis plan and its amendment are available in the [GitHub repository](https://github.com/I4Replication/AI-vertical/tree/main/PAP); Online Appendix Section OA7 documents the deposit history and departures from the planned procedures.

AI access was randomly assigned under a protocol specifying assignment within event and academic tier. The observed sample contains 286 participants across five events. The primary analysis retains 276: Ottawa (43), Toronto (53), Cambridge (87), University College London (40), and King’s College London (53). There are 37 undergraduates, 112 graduate students, and 127 professors or doctorate-holding researchers. The undergraduate group included final-year students and students about to complete, or who had just completed, their penultimate year. Graduate students include master’s and PhD students; the senior category includes postdoctoral researchers, faculty, and other doctorate-holding researchers. Each participant worked on one of 20 articles, five from each of four journals: American Economic Journal: Applied Economics, American Journal of Political Science, Psychological Science, and Management Science.

The organizers confirm that articles were randomly selected from studies with available replication materials and that they had no prior knowledge of coding errors in the selected articles. The focal reproduction was feasible with the available data. Accepted errors are reviewed participant discoveries, rather than an exhaustive inventory of discoverable defects.

The primary analysis excludes ten Toronto graduate and senior reports whose saved assignment records classify their discipline as Other/Unsupported and assign them outside discipline. Unrecognized subdisciplines were automatically classified as outside field, so this field-assignment status was deterministic. AI access was assigned separately. One undergraduate is included in eligible AI-effect analyses after correction of their recorded discipline to Economics. The supporting evidence and documentary limitations are reported in Online Appendix Section OA7. The remaining ten exclusions comprise five graduates and five senior researchers, with four assigned AI access and six human-only. Undergraduates remain outside the horizontal field-assignment comparison. Online Appendix Tables S38 and S39 retain the complete sample.

The vertical and horizontal studies use overlapping samples. The vertical study (Table 1) compares academic ranks among 203 within-discipline participants. Its computational and report models retain 202 observations after a singleton fixed-effect category is dropped; robustness models retain 201. The horizontal study (Table 2) contains 239 graduate and senior researchers, including 73 assigned outside their field. Its robustness models retain 238 observations. Undergraduates were eligible only for within-field assignment under the protocol. Panel B tests whether the gain from AI differs across field assignments. The original complete-sample outside-field contrast is retained as a sensitivity analysis, without treating deterministic assignments as randomized.

The main analysis follows communicated AI access. One participant received AI-assisted instructions from an organizer who used an older assignment sheet, despite a human-only entry in the saved randomization sheet. We classify that participant with the AI-assisted group. The original-record and leave-one-out sensitivity checks appear in Online Appendix Table S7; the vertical sample is unaffected because this participant worked outside their discipline.

### Outcome assessment

Participants reported whether their output reproduced the designated numerical result or figure from the assigned article. This measure records their assessment of the match, rather than an independent expert audit.

Four reviewers (lead authors JPAp, DVa, DMi, and LFi) assessed candidate coding errors and data irregularities against the cited code, data, and output. Unsupported claims were classified as false positives. Accepted errors were classified as major or minor according to their importance for the focal result. The review guide permits a major classification when correcting the problem could change the result’s sign, statistical significance, or substantive interpretation. The Online Appendix explains how this rule differs from the analysis plan’s requirement for demonstrated impact. Main counts sum accepted error records. Counting distinct underlying error groups preserves the positive average effects and the direction of the career-stage estimates (Online Appendix Table S25). Those differences remain suggestive and imprecise. False negatives count known error groups that the participant did not identify.

Twenty designated expert graders, including professors and doctorate-holding researchers, were assigned one article each within their field, with five graders per field. Each assessed proposals and reports about that article using the grading rubric. The retained sample contains 442 check reviews and 275 referee-report reviews, all matched to the grader’s paper and field. The Online Appendix documents the materials supplied to graders and the separate reproduction and error-review procedures. The current review cards omit explicit treatment and participant identifiers. The current cards do not establish what treatment, participant, or article information was visible when historical reviews were completed. Online Appendix Section OA7 documents the limits of that blinding record.

Expert-approved robustness checks meet four criteria: clear motivation, feasibility, novelty relative to the original article, and relevance to the validity of its empirical strategy. Approved checks with numerical results additionally require a digit in a result or coefficient field, screened for explicit nonexecution or year-only entries. We therefore measure numerical reporting rather than independently verified execution or correctness.

Experts graded the report along several dimensions: summary accuracy, literature placement, weakness diagnosis, recommendations, and clarity, plus an overall score. Appropriateness requires every component to score at least three. This constructed outcome differs from the direct binary judgment specified in the pre-analysis plan. Each item has one final expert assessment in the analysis. The archive does not contain repeated independent ratings, so it cannot be used to measure agreement between graders.

All submitted reports have expert grades. Eleven participants submitted no referee text and receive zeros; these are distinct from expert-assigned scores. One participant’s retained file contains only the report sheet, leaving their robustness outcomes unknown. We exclude that observation only from robustness models. Assigning the unknown binary outcomes either zero or one leaves the AI assistance effects positive (Online Appendix Table S17).

### Estimation and expertise comparisons

Main estimates use ordinary least squares with heteroskedasticity-robust standard errors. Models include separate event, article, and participant-discipline fixed effects. The vertical study models (Table 1) use within-discipline assignments and separate graduate and senior indicators, with undergraduates as the reference group. The interacted models include an AI assistance interaction for each of these two groups. Horizontal study models (Table 2) use eligible graduate and senior researchers and include rank, coding years, an indicator for missing coding-experience responses, and prior GPT familiarity. Full specifications, alternative estimators, and multiplicity sensitivity for the seven outcomes appear in the Online Appendix.

For participant $i$, the vertical model is

$$ Y_i = \alpha + \beta A_i + \gamma_G G_i + \gamma_R R_i + \delta_G A_i G_i + \delta_R A_i R_i + \lambda_{e(i)} + \mu_{p(i)} + \nu_{d(i)} + \varepsilon_i. $$ (1)

Here $A_i$ indicates AI access, $G_i$ graduate status, and $R_i$ senior-researcher status. Undergraduates are the reference group. The model uses within-field assignments. The fixed effects capture event $e$, assigned article $p$, and home discipline $d$.

Among graduate and senior researchers, the horizontal model is

$$ Y_i = \alpha + \beta A_i + \theta O_i + \delta A_i O_i + X_i^{\prime}\eta + \lambda_{e(i)} + \mu_{p(i)} + \nu_{d(i)} + \varepsilon_i, $$ (2)

where $O_i$ indicates an outside-field assignment. The controls $X_i$ contain rank, coding experience, an indicator for missing coding-experience responses, and prior GPT familiarity. In each main table, Panel A omits the AI interactions and Panel B includes them.

The planned event-by-article fixed effects created singleton cells and reduced sample retention. Separate fixed effects retain more participants. Some binary-response models also exhibited separation, and some count models had unstable estimates. We therefore use OLS for the main comparisons and report the alternative specifications and model diagnostics in the Online Appendix.

Interactions compare treatment gains across academic tiers and field assignments. Sixteen reports lack coding years; horizontal models use event-by-tier medians with an overall fallback, plus a missingness indicator. Complete-case checks instead omit participants without recorded coding years and re-estimate the same models. Coding experience is measured before the task. Supplementary pooled coding-experience analyses and their complete-case checks are presented in the Online Appendix.

Paper- and event-clustered sensitivity checks retain the primary point estimates and use CR2 covariance estimates with contrast-specific Satterthwaite tests [[54](#ref-54)]. Online Appendix Tables S20 and S21 report all main contrasts. The primary samples contain 19 or 20 paper clusters and five event clusters. With effective degrees of freedom as low as 2.59, event inference remains approximate. These checks do not reconstruct randomization or cluster participants by their home universities.

We also cluster by harmonized reported institution, joining organizations connected by multiple affiliations (Online Appendix Table S22). The comparison uses identical identifiable-institution records for HC1 and CR2 inference. Missing, generic and ambiguous affiliations are excluded, leaving 185 vertical and 223 horizontal observations (184 and 222 for robustness outcomes). These restrictions change the sample and point estimates. All additive AI effects remain positive; the vertical major-error effect is imprecise under both covariance estimators on this restricted sample.

### Robustness checks

Ten Toronto graduate and senior reports with deterministic outside-field assignments remain excluded from the main estimates. The undergraduate inclusion criterion and its documentary limitation are described in Online Appendix Section OA7. Online Appendix Tables S38 and S39 report the corresponding estimates with those participants included. The assignment issue and supplementary comparisons are documented in Online Appendix Section OA4.

### Component interactions and sensitivity analysis

The pre-analysis plan specified the vertical and horizontal expertise questions. The main tables report seven outcomes separately, with graduate students and senior researchers each compared with undergraduates. Main-table tests are two-sided and unadjusted for multiple comparisons. The Online Appendix reports component-only adjustments across the fourteen vertical interactions and seven horizontal interactions, separately and together.

The component specification curves are supplementary analyses informed by the baseline results. They vary article and event inclusion, overlap restrictions, fixed effects, treatment slopes, and baseline covariates. Each family is estimated with and without master’s students. The analysis record lists every attempted model. Participant-deletion checks are reported separately. These exercises describe sensitivity to analytical choices rather than the frequency of independent replications.

### Timing and the analysis record

Timing uses elapsed minutes from event-specific scheduled starts. Restricted time equals the observed milestone time or 420 minutes for a non-event. We examine the first accepted error of either severity and the first accepted major error separately. An error sample includes participants assigned an article with at least one accepted error of the relevant severity in the pooled adjudication record and with usable timing, including participants who found no error. The Online Appendix reports sample rules, timing estimates, and article and event exclusions.

### Recorded focus groups

Four recorded small-group debriefs from Ottawa document how participants approached the work. Recorded introductions describe twelve participants across sessions totaling approximately 129 minutes. We coded timestamped passages around how participants directed work, used assistance, and checked answers. We added themes that emerged from the discussions, retained contrary accounts, and distinguished the day’s experience from prior practice and speculation. The analysis used AI assistance and was informed by the quantitative results. The recordings include participant introductions, but the transcripts do not reliably identify the speaker of every later contribution. We therefore do not link individual passages to academic rank or experimental outcomes. These accounts develop hypotheses about AI-assisted work without estimating thematic prevalence or causal mediation. Participants consented to the recorded debriefs, as confirmed by the study organizer. The Online Appendix documents sources, coding, and the limits of the AI-assisted source review.

### AI-use statement

OpenAI models were used to assist with aspects of the research process and manuscript preparation, including the exploratory analysis of participant debriefs. The authors reviewed the AI-assisted outputs and take responsibility for the content of the manuscript.

## Data and materials

The pre-analysis plan and amendment are available in the [GitHub repository](https://github.com/I4Replication/AI-vertical/tree/main/PAP). A selected Appendix follows the references, containing the central supporting figures and tables. The Online Appendix contains detailed methods, further robustness checks, full model variants, grading instructions, and the protocol record. The public replication package is available on [GitHub (version 1.3.3)](https://github.com/I4Replication/AI-vertical/releases/tag/v1.3.3).

## References

1. Abel Brodeur, David Valenta, Alexandru Marcoci, et al. AI-assisted teams outperform AI-led teams but not human-only teams in assessing research reproducibility in quantitative social science. Proceedings of the National Academy of Sciences, 123 (22):e2524747123, 2026. ISSN 1091-6490. doi: 10.1073/pnas.2524747123.

2. David H. Autor. Why are there still so many jobs? The history and future of workplace automation. Journal of Economic Perspectives, 29(3):3–30, 2015. doi: 10.1257/jep.29.3.3.

3. Daron Acemoglu and Pascual Restrepo. Automation and new tasks: How technology displaces and reinstates labor. Journal of Economic Perspectives, 33(2):3–30, 2019. doi: 10.1257/jep.33.2.3.

4. David H. Autor. Applying AI to rebuild middle class jobs. Working Paper 32140, National Bureau of Economic Research, 2024.

5. Shakked Noy and Whitney Zhang. Experimental evidence on the productivity effects of generative artificial intelligence. Science, 381(6654):187–192, 2023. doi: 10.1126/science.adh2586.

6. Erik Brynjolfsson, Danielle Li, and Lindsey R. Raymond. Generative AI at work. The Quarterly Journal of Economics, 140 (2):889–942, 2025. doi: 10.1093/qje/qjae044.

7. Fabrizio Dell’Acqua, Edward McFowland, III, Ethan R. Mollick, et al. Navigating the jagged technological frontier: Field experimental evidence of the effects of artificial intelligence on knowledge worker productivity and quality. Organization Science, 37(2):403–423, 2026. doi: 10.1287/orsc.2025.21838.

8. Kevin Zheyuan Cui, Mert Demirer, Sonia Jaffe, Leon Musolff, Sida Peng, and Tobias Salz. The effects of generative AI on high-skilled work: Evidence from three field experiments with software developers. Management Science, 2026. doi: 10.1287/mnsc.2025.00535. Articles in Advance, published February 27, 2026.

9. Anil R. Doshi and Oliver P. Hauser. Generative AI enhances individual creativity but reduces the collective diversity of novel content. Science Advances, 10(28):eadn5290, 2024. doi: 10.1126/sciadv.adn5290.

10. Nicholas G. Otis, Rowan Clarke, Solène Delecourt, et al. The uneven impact of generative artificial intelligence on entrepreneurial performance: Evidence from a field experiment in Kenya. Management Science, 2026. doi: 10.1287/mnsc.2024.06909. URL https://pubsonline.informs.org/doi/10.1287/mnsc.2024.06909. Articles in Advance, published July 10, 2026.

11. Emma Wiles, Lisa Krayer, Mohamed Abbadi, Urvi Awasthi, Ryan Kennedy, Pamela Mishkin, Daniel Sack, and Francois Candelon. Generative AI and the temporary upskilling of knowledge workers. Nature Human Behaviour, 2026. doi: 10.1038/s41562-026-02566-6. URL https://doi.org/10.1038/s41562-026-02566-6.

12. Fabrizio Dell’Acqua, Charles Ayoubi, Hila Lifshitz, et al. The cybernetic teammate: A field experiment on generative AI and teamwork. Organization Science, 37(4):1217–1242, 2026. doi: 10.1287/orsc.2025.20702. URL https://pubsonline.informs.org/doi/10.1287/orsc.2025.20702.

13. Michelle Vaccaro, Abdullah Almaatouq, and Thomas Malone. When combinations of humans and AI are useful: A systematic review and meta-analysis. Nature Human Behaviour, 8:2293–2303, 2024. doi: 10.1038/s41562-024-02024-1.

14. Ashish Sharma, Inna W. Lin, Adam S. Miner, David C. Atkins, and Tim Althoff. Human–AI collaboration enables more empathic conversations in text-based peer-to-peer mental health support. Nature Machine Intelligence, 5:46–57, 2023. doi: 10.1038/s42256-022-00593-2.

15. Keren J. Kanarik, Wojciech T. Osowiecki, Yu (Joe) Lu, Dipongkar Talukder, Niklas Roschewsky, Sae Na Park, Mattan Kamon, David M. Fried, and Richard A. Gottscho. Human–machine collaboration for improving semiconductor process development. Nature, 616:707–711, 2023. doi: 10.1038/s41586-023-05773-7.

16. Alex Davies, Petar Veličković, Lars Buesing, et al. Advancing mathematics by guiding human intuition with AI. Nature, 600: 70–74, 2021. doi: 10.1038/s41586-021-04086-x.

17. Chris Lu, Cong Lu, Robert Tjarko Lange, Yutaro Yamada, Shengran Hu, Jakob Foerster, David Ha, and Jeff Clune. Towards end-to-end automation of AI research. Nature, 651:914–919, 2026. doi: 10.1038/s41586-026-10265-5.

18. Eser Aygün, Anastasiya Belyaeva, Gheorghe Comanici, et al. An AI system to help scientists write expert-level empirical software. Nature, 654:909–916, 2026. doi: 10.1038/s41586-026-10658-6.

19. Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik Narasimhan. SWE-bench: Can language models resolve real-world GitHub issues? In International Conference on Learning Representations, 2024. URL https://arxiv.org/abs/2310.06770.

20. Shraddha Barke, Michael B. James, and Nadia Polikarpova. Grounded Copilot: How programmers interact with code-generating models. Proceedings of the ACM on Programming Languages, 7(OOPSLA1), 2023. doi: 10.1145/3586030. URL https://doi.org/10.1145/3586030.

21. David H. Autor, Frank Levy, and Richard J. Murnane. The skill content of recent technological change: An empirical exploration. The Quarterly Journal of Economics, 118(4):1279–1333, 2003. doi: 10.1162/003355303322552801.

22. Daron Acemoglu and David Autor. Skills, tasks and technologies: Implications for employment and earnings. In Handbook of Labor Economics, volume 4B, pages 1043–1171. Elsevier, 2011. doi: 10.1016/S0169-7218(11)02410-5.

23. Tyna Eloundou, Sam Manning, Pamela Mishkin, and Daniel Rock. GPTs are GPTs: Labor market impact potential of LLMs. Science, 384(6702):1306–1308, 2024. doi: 10.1126/science.adj0998.

24. Guillermo Cruces, Diego Fernández Meijide, Sebastian Galiani, Ramiro H Gálvez, and María Lombardi. Does generative AI narrow education-based productivity gaps? evidence from a randomized experiment. Working Paper No. 34851, National Bureau of Economic Research, 2026.

25. Leonardo Gambacorta, Han Qiu, Shuo Shan, and Daniel M Rees. Generative AI and labour productivity: A quasi experiment on coding. Journal of Financial Stability, 84:101543, 2026. doi: 10.1016/j.jfs.2026.101543.

26. Morgan R. Frank, David Autor, James E. Bessen, Erik Brynjolfsson, Manuel Cebrian, David J. Deming, Maryann Feldman, Matthew Groh, José Lobo, Esteban Moro, Dashun Wang, Hyejin Youn, and Iyad Rahwan. Toward understanding the impact of artificial intelligence on labor. Proceedings of the National Academy of Sciences, 116:6531–6539, 2019. doi: 10.1073/pnas.1900949116.

27. Priyan Vaithilingam, Tianyi Zhang, and Elena Glassman. Expectation vs. experience: Evaluating the usability of code generation tools powered by large language models. In CHI Conference on Human Factors in Computing Systems Extended Abstracts, pages 1–7. Association for Computing Machinery, 2022. doi: 10.1145/3491101.3519665. URL https://doi.org/10.1145/3491101.3519665.

28. National Academies of Sciences, Engineering, and Medicine. Reproducibility and Replicability in Science. National Academies Press, 2019. ISBN 978-0-309-48616-3. doi: 10.17226/25303. URL https://www.nap.edu/catalog/25303.

29. Anthropic. Claude 3.7 Sonnet and Claude Code. Research preview announcement, February 24 2025. URL https://www.anthropic.com/news/claude-3-7-sonnet.

30. OpenAI. Introducing Codex. Research preview announcement, May 16 2025. URL https://openai.com/index/introducing-codex/.

31. Minkyu Shin, Jin Kim, Bas van Opheusden, and Thomas L. Griffiths. Superhuman artificial intelligence can improve human decision-making by increasing novelty. Proceedings of the National Academy of Sciences, 120:e2214840120, 2023. doi: 10.1073/pnas.2214840120.

32. Feiyang Yu, Alex Moehring, Oishi Banerjee, Tobias Salz, Nikhil Agarwal, and Pranav Rajpurkar. Heterogeneity and predictors of the effects of AI assistance on radiologists. Nature Medicine, 30:837–849, 2024. doi: 10.1038/s41591-024-02850-w.

33. Ajay Agrawal, Joshua S. Gans, and Avi Goldfarb. Do we want less automation? Science, 381(6654):155–158, 2023. doi: 10.1126/science.adh9429.

34. Kyogo Kanazawa, Daiji Kawaguchi, Hitoshi Shigeoka, and Yasutora Watanabe. AI, skill, and productivity: The case of taxi drivers. Management Science, 72(2):1376–1388, 2026. doi: 10.1287/mnsc.2023.01631.

35. Flavio Calvino, Jelmer Reijerink, and Lea Samek. The effects of generative AI on productivity, innovation and entrepreneurship. OECD Artificial Intelligence Papers 39, OECD Publishing, 2025.

36. David Autor, Tanya Rodchenko, Josh Martin, Zanna Iscenko, Scott Strand, David Pearl, and Melissa Ferere. Does AI assistance enhance or erode expertise? evidence from a three-month field experiment in patent drafting. Working Paper No. 35720, National Bureau of Economic Research, 2026. URL https://www.nber.org/papers/w35720. Author manuscript dated October 7, 2026.

37. Simone Daniotti, Johannes Wachs, Xiangnan Feng, and Frank Neffke. Who is using AI to code? global diffusion and impact of generative AI. Science, 391:831–835, 2026. doi: 10.1126/science.adz9311.

38. Sida Peng, Eirini Kalliamvakou, Peter Cihon, and Mert Demirer. The impact of AI on developer productivity: Evidence from GitHub Copilot. arXiv preprint arXiv:2302.06590, 2023.

39. Joel Becker, Nate Rush, Elizabeth Barnes, and David Rein. Measuring the impact of early-2025 AI on experienced open-source developer productivity, 2025. Version 2, July 25, 2025.

40. Lingfei Wu and Bogdan Vasilescu. AI raises the productivity bar. Science, 391:763–764, 2026. doi: 10.1126/science.aef5239.

41. Andreas Fügener, Dominik D. Walzner, and Alok Gupta. Roles of artificial intelligence in collaboration with humans: Automation, augmentation, and the future of work. Management Science, 72(1):538–557, 2026. doi: 10.1287/mnsc.2024.05684.

42. Gagan Bansal, Besmira Nushi, Ece Kamar, Eric Horvitz, and Daniel S Weld. Is the most accurate AI the best teammate? Optimizing AI for teamwork. In Proceedings of the AAAI Conference on Artificial Intelligence, volume 35, pages 11405–11414, 2021. doi: 10.1609/aaai.v35i13.17359.

43. Bryan Wilder, Eric Horvitz, and Ece Kamar. Learning to complement humans. In Proceedings of the 29th International Joint Conference on Artificial Intelligence, pages 1526–1533, 2020. doi: 10.24963/ijcai.2020/212.

44. Sebastian Raisch and Kateryna Fomina. Combining human and artificial intelligence: Hybrid problem-solving in organizations. Academy of Management Review, 50(2):441–464, 2025. doi: 10.5465/amr.2021.0421. URL https://journals.aom.org/doi/abs/10.5465/amr.2021.0421.

45. Ethan Goh, Robert Gallo, Jason Hom, et al. Large language model influence on diagnostic reasoning: A randomized clinical trial. JAMA Network Open, 7(10):e2440969, 2024. doi: 10.1001/jamanetworkopen.2024.40969.

46. Linda J Skitka, Kathleen L Mosier, and Mark Burdick. Does automation bias decision-making? International Journal of Human-Computer Studies, 51(5):991–1006, 1999. doi: 10.1006/ijhc.1999.0252.

47. Gagan Bansal, Tongshuang Wu, Joyce Zhou, et al. Does the whole exceed its parts? The effect of AI explanations on complementary team performance. In Proceedings of the 2021 CHI conference on human factors in computing systems, pages 1–16, 2021. doi: 10.1145/3411764.3445717.

48. Helena Vasconcelos, Matthew Jörke, Madeleine Grunde-McLaughlin, Tobias Gerstenberg, Michael S Bernstein, and Ranjay Krishna. Explanations can reduce overreliance on AI systems during decision-making. Proceedings of the ACM on Human-Computer Interaction, 7(CSCW1):1–38, 2023. doi: 10.1145/3579605.

49. Zana Buçinca, Maja Barbara Malaya, and Krzysztof Z Gajos. To trust or to think: Cognitive forcing functions can reduce overreliance on AI in AI-assisted decision-making. Proceedings of the ACM on Human-Computer Interaction, 5(CSCW1):1–21, 2021. doi: 10.1145/3449287.

50. Gary S. Becker. Investment in human capital: A theoretical analysis. Journal of Political Economy, 70(5, Part 2):9–49, 1962. doi: 10.1086/258724.

51. Yoram Ben-Porath. The production of human capital and the life cycle of earnings. Journal of Political Economy, 75(4, Part 1):352–365, 1967. doi: 10.1086/259291.

52. Matthew Beane. Shadow learning: Building robotic surgical skill when approved means fail. Administrative Science Quarterly, 64(1):87–123, 2019. doi: 10.1177/0001839217751692.

53. Hamsa Bastani, Osbert Bastani, Alp Sungu, Haosen Ge, Özge Kabakcı, and Rei Mariman. Generative AI without guardrails can harm learning: Evidence from high school mathematics. Proceedings of the National Academy of Sciences, 122(26): e2422633122, 2025. doi: 10.1073/pnas.2422633122.

54. James E. Pustejovsky and Elizabeth Tipton. Small-sample methods for cluster-robust variance estimation and hypothesis testing in fixed effects models. Journal of Business & Economic Statistics, 36(4):672–683, 2018. doi: 10.1080/07350015.2016.1247004. URL https://doi.org/10.1080/07350015.2016.1247004.
