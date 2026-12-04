# Meta-Analysis of Field Studies on Beauty and Professional Success

## FRONTMATTER

Zuzana Irsova^{a,b,†}, Tomas Havranek^{a,b,c,†}, Kseniya Bortnikova^{a}, Martina Luskova^{a}, and František Bartoš^{d}

^{a} Charles University, Prague

^{b} Meta-Research Innovation Center, Stanford

^{c} Centre for Economic Policy Research, London

^{d} University of Amsterdam

December 4, 2026

∗ Corresponding author: Zuzana Irsova, irsova.com. Contact email: zuzana.irsova@fsv.cuni.cz. † These authors contributed equally to this work. Data and code are available in the OSF project of this review at doi.org/10.17605/OSF.IO/UVTYX and in our online appendix at meta-analysis.cz/beauty.

## ABSTRACT

Common wisdom suggests that beauty helps in the labor market. Following a registered protocol, we collect 2,958 estimates from 192 field studies. The reported beauty premium of about 5% per standard deviation of beauty falls to about 4% after correction for publication bias and other small-study effects. The corrected mean correlation is 0.08 (95% credible interval 0.06 to 0.10). The beauty premium is similar for earnings and productivity, which weighs against discrimination based on employer tastes for beauty. With a control for measured cognitive ability, the occupation-weighted premium is 1.7% (95% confidence interval −1.0 to 4.4). A Bayesian model with the same control gives no clear evidence for or against a remaining premium. For sex workers, whose appearance is a direct input, the premium remains large. Elsewhere, the beauty premium is much smaller than the literature suggests once publication bias and measured ability are accounted for.

## Keywords: Beauty premium, productivity, meta-analysis, model uncertainty, publication bias

## 1 | Introduction

According to the authoritative 2011 survey by Hamermesh^{1}, people in the top third of looks earn about 5% more compared with average-looking people. But individual studies have yielded divergent results. What explains the dispersion in results? Does the mean association imply that employers discriminate based on their taste for employees’ beauty? The answers have consequences for anti-discrimination law and compensation after accidents damaging looks. In his narrative survey Hamermesh^{1} could not make strong conclusions on these questions. Fifteen years later, enough studies have been published to allow us to examine both questions formally using meta-analysis, the quantitative method of research synthesis. We follow a protocol registered before the database searches, with a six-database search designed by an information specialist.

Two existing studies are especially relevant for our analysis. First, Nault et al.^{2} provide a summary of previous meta-analyses related to the effect of beauty on various outcomes and personal characteristics. The meta-analyses, in line with Hamermesh^{1}, suggest a robust positive correlation between beauty and success. Nevertheless, the previous meta-analyses mostly focus on laboratory experiments with indirect external validity for the labor market and report standardized coefficients (such as correlation or Cohen’s d). We report both correlations and economic effects (the percent increase in earnings following a one-standard-deviation increase in beauty). Moreover, the meta-analyses neither correct the literature for publication bias nor try to systematically tackle model uncertainty. Nault et al.^{2} conclude their survey of meta-analyses by observing that, aside from earnings, beauty is also correlated with other characteristics of employees, which they read as more consistent with statistical than taste-based discrimination.

A second study intimately related to ours is Stinebrickner et al.^{3}. Using unique data with detailed information on job tasks, the authors show that the beauty premium exists only in jobs where interpersonal interaction is important. The results of Stinebrickner et al.^{3} and Nault et al.^{2} present independent evidence against employer taste-based discrimination in relation to beauty. Our main contribution on top of these and other studies is threefold. First, we search for field studies from economics and neighboring disciplines and measure the beauty premium. Second, we examine how sensitive the premium is to publication bias. Third, using methods that address model uncertainty we trace the differences in results to differences in estimation context. Doing so allows us to gauge the effect of omitted variables, measurement error, and other identification issues.

Publication bias and other small-study effects make reported estimates correlate with their standard errors: reported results can represent a systematically different subset of all results obtained by researchers, and less precise studies can also differ in design. The problem is ubiquitous in economics^{4,5}, and Ioannidis et al.^{4} show that the typical estimate is exaggerated twofold due to the bias. Other recent papers document the extent of the problem^{6–15}. The baseline bias-correction method that we use is robust Bayesian meta-analysis (RoBMA), which averages existing bias-correction methods^{16–19}.

Most meta-analysis techniques correct for publication bias by exploiting the property of standard regression analysis: estimates should be independent of their standard errors. These techniques attribute any correlation to publication bias: large standard errors, given by noise in data or methods, must be compensated by large point estimates to produce statistical significance. It follows that more precise estimates are less likely to be biased. This is, however, a strong assumption, and a variety of mechanisms can produce a correlation between estimates and standard errors even in the absence of publication bias. For example, Keane and Neal^{20} show that, with instrumental variables, the correlation arises naturally. Method choices may affect both estimates and standard errors systematically. Precision can be p-hacked (changed by changing specification in order to achieve statistical significance), which introduces reverse causality. We therefore report two estimators that relax the assumption, the meta-analysis instrumental variable estimator (MAIVE)^{21} and right-truncated meta-analysis (RTMA)^{22}.

Our other major contribution is a detailed examination of the link between estimation context and the beauty premiums reported in the literature. Because randomized controlled trials on the effect of beauty on earnings are infeasible, and convincing instruments are hard to come by^{23}, the bulk of the literature relies on ordinary least squares and tries to control for observable characteristics that might be correlated with earnings or beauty. We collect 34 variables that reflect the context in which the premiums are obtained: measurement of beauty (e.g. photo-rated vs. interviewer-rated), measurement of success (earnings or different proxies for productivity), occupation characteristics (e.g. interpersonal intensity, output measurability), method choice (e.g. control for cognitive skills or social skills), and publication characteristics (e.g. publication status and journal impact factor).

Due to the large number of factors plausibly capturing estimation context and leading to different results, we face substantial model uncertainty: it is unclear ex ante which variables should be included in the final model. The natural response to model uncertainty is Bayesian model averaging (BMA)^{24–27}. BMA runs many regressions with different combinations of controls and then makes a weighted average over them with weights proportional to data fit and parsimony. To account for potential collinearity we use the dilution prior^{28}.

An important issue in the literature on the beauty premium is attenuation bias^{23,29,30}. While Hamermesh^{1} shows that, across cultures, there is surprising agreement on what it means to be beautiful, some measurement error is inevitable. If the measurement error is classical, techniques such as ordinary least squares will yield beauty premiums that are biased toward zero. Two general strategies to combat the problem have been suggested in the literature. First, instrumental variables: for example, Hamermesh et al.^{31} instrument children’s looks by their mother’s, and Gu and Ji^{32} use the looks of other blood relatives. While these instruments can also help with other endogeneity issues, we believe that they are most likely to be useful in reducing attenuation bias. Second, some studies try to limit measurement error by employing a large number of raters or by using software rating.

Our main finding is that the observed association between beauty and earnings does not imply that beauty itself affects outcomes in the labor market. The mean premium reported in the literature is 4.8% per standard deviation of beauty (2,213 estimates from 138 studies; Figure 1). Correcting for publication bias lowers the mean premium from about 5% to about 4%; in correlations, which add 54 studies, the corrected mean is 0.081. With a control for measured cognitive ability, the occupation-weighted premium is 1.7% (95% confidence interval, CI, −1.0 to 4.4). RoBMA with the same control does not settle whether any premium remains. For sex workers the premium remains large. These findings suggest that much of the reported premium reflects the correlation of beauty with other characteristics. We also find that the beauty premium is similar for earnings and (imperfect) measures of productivity, such as sales, research output, and study outcomes. If the beauty premium reported in the literature was due to taste-based discrimination by employers, we would expect a larger correlation of beauty with earnings than with productivity. We find little evidence that proxies for attenuation bias are associated with the reported premium. Our findings qualify the frequently cited conclusion in Hamermesh’s narrative survey that “beauty pays” in the labor market^{1}.

## 2 | Results

### 2.1 | Conceptual Background

Physical attractiveness has long been reported to shape how individuals are perceived and rewarded in education and criminal justice as well as in labor markets. In employment settings, those judged to be more attractive tend to earn higher wages, receive better evaluations, and have more favorable hiring prospects than others^{33,34}. But even putting aside potential omitted variables and publication bias, the reported size and nature of this “beauty premium” vary, sometimes substantially, across jobs and social groups, as Figure 2 illustrates for our meta-analysis data. The literature reviewed below points to several mechanisms linking appearance to labor-market outcomes.

Economic models typically distinguish between taste-based discrimination, in which decision-makers simply prefer attractive individuals, and statistical discrimination, where appearance is treated as a signal of unobserved productivity^{33}. Both frameworks help explain empirical patterns reported in the literature, but they set aside the psychological and sociological dimensions of how attractiveness is perceived and rewarded.

Psychologists emphasize perceptual bias, especially the halo effect: the tendency to attribute intelligence, competence, and warmth to attractive individuals^{35–38}. This tendency can influence treatment in school, hiring, and evaluation, even when actual performance does not differ. For example, Zebrowitz et al.^{39} report that facial cues linked to attractiveness systematically affect perceived intelligence, independent of measured ability. Such effects are especially pronounced when evaluations are subjective or involve limited information.

For sociologists, attractiveness may function as a form of capital. Bourdieu’s concept of social capital^{40} captures how beauty can help people gain access to influential networks or resources. Hakim^{41,42} introduces erotic capital as a distinct asset, comprising physical appearance, charisma, and self-presentation, that is convertible into social or economic advantage, particularly in settings where personal impression matters.

Attractiveness could also shape outcomes through developmental feedback over the life course. Attractive children achieve slightly higher test scores and attain more schooling, early advantages that may reflect social feedback mechanisms, although the precise channels remain debated^{31}. If the differences accumulate over time, they influence both cognitive and non-cognitive development. In longitudinal data, more attractive adolescents tend to earn higher wages as adults^{30}, and these effects may reflect subtle but persistent differences in how individuals of equal underlying ability are treated.

Some evolutionary psychologists have proposed a biological correlation between beauty and intelligence, potentially driven by assortative mating or shared heritable factors^{43–45}. Both mechanisms are well documented in other domains^{46,47}. The idea behind assortative mating is that intelligent individuals are more likely to partner with attractive ones and have offspring with both traits. While the link is logically possible, the evidence is limited. A large genetically informed study by Mitchem et al.^{48} finds no meaningful phenotypic or genetic correlation between attractiveness and general intelligence.

The beauty premium also seems to vary systematically across job characteristics. It tends to be reported as strongest in interpersonal or client-facing roles, such as sales, education, or hospitality, where physical appearance might plausibly influence persuasion, rapport, or customer satisfaction^{3,49}. In contrast, it is often reported as negligible in solitary or technical roles where output is measurable and appearance plays no obvious role. The literature points to two features as particularly important: the degree of interpersonal interaction required, and the subjectivity of performance evaluation.

Finally, the rewards to beauty can be shaped by culture and identity. In societies that devote more economic resources to appearance (for example, higher per-capita spending on grooming and cosmetics) beauty may carry greater economic value. But standards of attractiveness are not universally applied. Romi^{50} reports cultural and gender differences in the beauty premium, particularly in industries where personal presentation and public engagement matter most.

Empirical estimates of the beauty premium are inconsistent: reported premiums range from negligible to large even within individual contexts and countries, as Figure 1 and Figure 2 demonstrate. We conduct a meta-analysis to identify systematic patterns in the evidence and to correct for publication bias. This approach allows us to assess when beauty appears to matter and to what extent the premium reflects differences in measured ability.

### 2.2 | Publication Bias

Publication bias, broadly defined, is the difference between the mean reported result and the mean result originally obtained by researchers. The meta-analysis literature sometimes distinguishes between narrowly defined publication bias and p-hacking^{51}. When the distinction is made, publication bias denotes the decision to report an estimate or hide it in a file drawer. P-hacking then denotes the process by which researchers adjust their model to make their estimates more publishable—for example, more statistically significant. Given that under extreme p-hacking no limits exist for the resulting estimates, no model can convincingly account for p-hacking. Most meta-analysis techniques were developed with narrowly defined publication bias in mind. Some of them, though, also address many plausible forms of p-hacking. We use the term publication bias in its more general meaning, separating it from p-hacking only when necessary. Where the evidence is a correlation between estimates and their standard errors, we speak of publication bias and other small-study effects.

Figure 3 shows visual diagnostics of publication bias. In Panel (a) we report the distribution of the estimates. An asymmetrical histogram may signal publication bias, perhaps against negative estimates of the beauty premium, but can also be consistent with heterogeneity and no bias. We observe asymmetry toward large positive estimates. A more informative diagnostic of publication bias is the so-called funnel plot^{52,53}, shown here in Panel (b) with contours at conventional significance levels. It is a scatter plot of estimated beauty premiums on the horizontal axis against their standard error on a reversed vertical axis. The most precise estimates at the top of the figure are close to each other, while less precise estimates at the bottom are more widely dispersed.

In the absence of publication bias and other small-study effects, the funnel should be symmetrical. Panel (b) in Figure 3 suggests that, for the literature on the beauty premium, the funnel plot is not symmetrical: large imprecise estimates are more common than small, and especially negative, imprecise estimates. (It is also apparent that the funnel for sex workers is completely different from the rest of the data, which is why we also report the analysis without sex workers.) In other words, estimates are positively correlated with their standard errors. The correlation arises if researchers prefer positive or statistically significant estimates, but also if less precise studies differ in design. Such a preference is compatible with many insignificant estimates: about half of our premium estimates have a t-statistic below 1.96 in absolute value.

Panel (c) in Figure 3 and the caliper tests of Supplementary Table S10 show that around zero, positive t-statistics outnumber negative ones by about three to two in windows of 0.2 to 0.5, but not in narrower windows. At 1.96 no window shows a significant excess. Panel (d) shows how our baseline model, three-level RoBMA, fits the distribution of z-statistics. The fit is not perfect, but unlike random effects it captures the jump at zero.

RoBMA is a weighted average of several bias-correction techniques (both selection models and techniques based on the funnel plot), with weights proportional to data fit and model parsimony^{16–19}. We use two versions of RoBMA: the simple one, which treats estimates as independent, and the three-level one, which accounts for the correlation among estimates from the same study. RoBMA has two main advantages. First, it reduces possible p-hacking at the meta-analysis level, because meta-analysts do not choose the individual correction model (out of the great number available) but use a well-established mechanism that assigns weights to each individual model. Second, it works even in small samples. This is especially important in our case because for many contexts we have limited sample sizes.

The main results for the overall sample are reported in Table 1. In three-level RoBMA the mean beauty premium is 5.1% without the correction for publication bias and 4.0% with it (95% credible interval, CrI, 2.8 to 5.2). The model puts all the weight of its bias models on selection by sign and significance: positive estimates insignificant at 10% are 0.66 times as likely to be reported as positive ones significant at 5%, and negative estimates 0.30 times. Clustering by data source gives 3.9%. So does a version with correlated sampling errors, which attributes the correction almost entirely to its funnel-plot techniques (Supplementary Table S14). Simple RoBMA yields a mean close to zero, the selection model^{54} 0.9%, and PET-PEESE^{55} 3.9% with a wide interval. The three-level estimates change little when we drop three very precise studies, to which simple RoBMA and PET-PEESE are sensitive, or restrict the sample by search source (Supplementary Tables S13 and S1). Two estimators allow for p-hacking, but neither is informative in these data. MAIVE^{21} has a weak instrument (sample size). RTMA^{22} yields 5.1% but assumes that estimates other than positive significant ones are reported whatever their sign, which three-level RoBMA contradicts. Because estimates within studies are strongly correlated, we rely, as registered, on the three-level models and conclude that the mean beauty premium corrected for publication bias is about 4%, down from about 5%. This mean summarizes premiums that differ widely: the total heterogeneity standard deviation is 6.9 percentage points and the 95% prediction interval runs from −9.6% to 17.6%.

Part 2 of Table 1 shows that the corrected premium is 3.7% without sex workers and 1.75% in the subsample with an objective cognitive control or a quasi-experimental design (95% CrI 0.00 to 3.30; Bayes factor BF^{10} = 4.9 for a premium, Supplementary Table S12). For standardized outcomes the corrected premium is 0.070 standard deviations per standard deviation of beauty. Table 2 shows corrected means by context (in its RoBMA blocks, given that a premium exists). Without a cognitive or non-cognitive skill control the premium is 5.1%, with one or both between 1.8% and 2.9%, and among the categories with a control the Bayes factors favor no difference (Supplementary Table S19). Among job characteristics, output measurability shows the clearest difference: the premium is −2.0% (95% CrI −4.1 to 0.0) where output is hard to measure, against 5.3% and 4.7% in the other bands. We read this difference with caution. The low band holds 14 studies, and no such difference appears in correlations (Supplementary Table S17). The corrected premium is similar for earnings and productivity (the Bayes factor favors no difference, BF^{10} = 0.084). It is about one percentage point smaller for women than for men (−0.96, 95% CrI −1.41 to −0.52; −0.99 without sex workers), although the raw mean is higher for women (Supplementary Tables S8 and S19). We do not interpret the other contrasts of Table 2 (Supplementary Tables S19 and S20).

As registered, we repeat the analysis in correlations. This adds 54 studies without a computable premium. Most of the 2,958 correlations from 192 studies are partial correlations from regressions, and we pool the zero-order ones with them. In Part 3 of Table 1 the corrected mean correlation of three-level RoBMA is 0.081 (95% CrI 0.062 to 0.097); with the control for measured cognitive ability the mean partial correlation is 0.047, given that an association exists (95% CrI 0.029 to 0.063, Supplementary Table S16).

### 2.3 | Heterogeneity

This section has two goals. First, we examine whether our findings regarding publication bias are robust to the inclusion of controls reflecting study design. The approach complements the corrections of the previous section by controlling explicitly for observable data and method choices, including those traditionally linked to “risk of bias” in meta-analysis. Second, we examine why, on top of differences in the propensity for publication bias, the estimates reported in the literature vary so much, extending the subgroup analysis of the previous section. The variables reflecting study context, as well as the Bayesian model averaging approach (BMA) used to link this context to reported beauty premiums, are described in the Methods section. Our online appendix (meta-analysis.cz/beauty) shows how each estimate is coded. Supplementary Table S25 repeats the BMA without the standard-error term and, separately, on unwinsorized data.

Figure 4 presents a graphical summary of Bayesian model averaging results. On the vertical axis the explanatory variables are ranked according to their posterior inclusion probabilities from the highest at the top to the lowest at the bottom. In other words, the variables shown at the top are the ones most useful in explaining differences in the reported beauty premiums. The horizontal axis shows the values of the cumulative posterior model probability, the model weight used in BMA. The models on the left display the best combination of data fit and parsimony. The figure shows that 15 of the 34 variables that we consider reach a posterior inclusion probability of 0.5, among them the standard error (proxy for publication bias and other small-study effects), the control for measured cognitive ability, and the dummy variable for sex workers.

Table 3 shows the numerical results of Bayesian model averaging and a simple stepwise regression provided as a frequentist robustness check. The posterior mean in BMA is the model-averaged regression coefficient on the corresponding study characteristic: for example, estimates that control for measured cognitive ability are typically lower than estimates that ignore it (posterior mean −1.4 percentage points, inclusion probability 0.89). The standard error and the dummy variable for sex workers, whose premiums exceed those of other occupations by about 8 percentage points, have inclusion probabilities of 1.00. The frequentist check in the right-hand part of Table 3 retains all three. Estimates with a non-cognitive skill control show a low premium in Table 2, but with other characteristics held fixed the control adds little (inclusion probability 0.03). Estimates that control for education or ethnicity are also lower (inclusion probabilities 0.97 and 1.00), and other variables above 0.95 include beauty spending, electoral success, publication in a journal, rated men, citations and the year of the data.

The analysis of heterogeneity yields three findings. First, the association of estimates with their standard errors is robust to explicit control for observables. Second, many aspects related to estimation context are systematically associated with the reported premiums—but not the variables potentially associated with the extent of attenuation bias (algorithmic beauty rating, number of raters, IV estimation). Table 2 compares one characteristic at a time, while the BMA holds the others fixed. In the BMA, earnings, teaching and research outcomes, and electoral success have positive coefficients relative to other outcomes, with inclusion probabilities above 0.5, and premiums are also larger where personal care takes a larger share of household spending. In Table 2, the premium is similar for earnings and for productivity as a whole. Third, beyond publication bias and outside sex work, the beauty premium is lower in estimates that control for measured cognitive ability.

The third point is best illustrated by computing the mean beauty premium conditional on correcting for publication bias and controlling for measured cognitive ability (Table 4). In BMA the implied premium for the full sample (Part 1) is 1.6% (95% CI −0.6 to 3.9). For sex workers it is 9.5% (95% CI 5.8 to 13.2), and in the other contexts of Part 2 it lies between −0.1% for students and 4.6% for politicians. Within the 15 studies that report estimates with and without the control, the premium is 2.7 percentage points lower with it (95% CI 0.7 to 4.7; a post hoc comparison, Supplementary Table S22). Because the occupations examined in the beauty literature are not representative of the entire economy, we weight the occupation-specific estimates of Part 4 by US employment: occupations with an employment figure, together 19% of US employment, enter with their own means, and other employment gets the unweighted mean of the 13 occupation means. Doing so yields a mean beauty premium of 1.7% (95% CI −1.0 to 4.4). The estimate is precise enough to rule out the reported premium of about 5%. Three-level RoBMA with the same control (Part 3) averages over models with and without a premium and does not settle whether any premium remains (BF^{10} = 0.62): the model-averaged mean is 0.65% (95% CrI 0.00 to 2.69), and if a premium exists it is about 1.7% (95% CrI 0.4 to 3.0). We estimate the occupation-weighted premium with a frequentist model because the corresponding RoBMA model did not converge under our priors (Methods). Under the default priors of the RoBMA package it converges and, given a premium, yields a similar estimate (Part 4). Three different computations from the same data (BMA, the occupation-weighted estimate and RoBMA given a premium) arrive at nearly the same value.

## 3 | Discussion

Across the literature, we find a reported beauty premium of about 5% that falls to about 4% after correcting for publication bias, a mean around which premiums differ widely (95% prediction interval −9.6% to 17.6%). The occupation-weighted premium with a control for measured cognitive ability is 1.7% (95% CI −1.0 to 4.4), and three-level RoBMA with the same control does not settle whether any premium remains. If a premium exists, RoBMA puts it at about the same value, as does BMA (Table 4). With any cognitive control, measured or perceived, the occupation-weighted premium changes little (Supplementary Table S31). A natural interpretation is that attractiveness correlates with accumulated human capital more than with an independent market value of appearance. Developmental evidence is consistent with this view: attractive children attain slightly higher test scores and complete more education^{31}. If beauty maps into schooling and measured ability early in life, conditioning on those factors should absorb much of the premium, as we find.

Similar premiums for earnings and productivity are more consistent with the tastes of customers, voters or evaluators, which raise measured productivity along with pay, than with those of employers. The lower premium with the ability control does not align fully with standard models of statistical discrimination: under those models, appearance is a proxy for unobserved productivity, and a residual premium should persist even after ability is controlled. Instead, our results suggest that appearance proxies for measured skill differences reported in primary studies, with a small payoff, if any, when a study measures ability. Under a developmental reading, cognitive ability could act as a mediator instead of a confounder. Thus, while we do not find strong evidence of substantial direct discrimination, beauty could remain economically significant as a driver of human capital acquisition that the labor market later rewards.

Premiums are also lower with a non-cognitive control alone (Table 2), but with other study characteristics held fixed that control has little support (Table 3). Laboratory and field studies both suggest that attractiveness can influence judgments in information-poor or subjective settings, especially in customer-facing or interpersonal tasks^{3,34,36,37}. In our meta-analysis, however, we fail to uncover sizable systematic differences in the premium across occupations or industries (with the exception of sex work), and where output is hard to measure the premium is, if anything, lower. Together with the lower premium after conditioning on ability, this pattern is not what we would expect if non-cognitive traits or evaluator bias were the dominant drivers in typical wage settings.

Our results cannot be interpreted as supporting a strong genetic or biological link between beauty and intelligence. A twin-based study reports little to no phenotypic or genetic association between facial attractiveness and general intelligence in the available data^{48}, and earlier claims of a genetic relationship^{44,45} have so far not been corroborated by subsequent large-sample research. The weight of evidence points to educational and developmental mechanisms and a small residual payoff, if any, to appearance per se once measured ability is accounted for.

Our analysis has two main limitations. First, random errors in beauty measurement can bias the reported estimates, and meta-analysis, downwards. While we cannot fully correct for what almost certainly is an attenuation bias in the literature, we use three strategies to gauge the extent of the problem: comparison of OLS and IV estimates, comparison of human and software rating, and comparison based on the number of raters. More raters or software rating should plausibly diminish measurement error. Because the IV estimates in the literature are unlikely to help with omitted variables or reverse causality, under the assumption of a classical measurement error the difference between OLS and IV serves as a proxy for attenuation bias^{56}. We find little evidence that IV and OLS estimates differ systematically (the comparison is imprecise) or that the number of raters or software rating matters.

Second, for most primary studies we do not have detailed data on job tasks that would allow us to cleanly separate occupations where beauty is likely to be a productive factor; Stinebrickner et al.^{3} have such data and find no beauty effects in jobs without substantial interpersonal interaction. In a meta-analysis setting we can separate beauty premium estimates for occupations where looks are likely to be especially important (lawyers, politicians, etc.) from those where looks are unlikely to matter much (analysts, researchers, etc.). We put sex workers aside as a special category where beauty is a key productive characteristic. Our results show that sex workers have much larger beauty premiums than other occupations, but we fail to find systematic differences in the premium among the remaining categories.

Our question concerns labor-market outcomes, so we focus on field studies. A comparison with laboratory studies, which can vary appearance by design, remains for future work. Beauty and success are associated, but because the evidence is observational and premiums differ widely, we are not confident that beauty itself pays.

## 4 | Methods

### 4.1 | Data

We focus on studies conducted in field settings. Laboratory studies on the subject exist, most prominently the maze experiment by Mobius and Rosenblat^{34}, especially in the field of psychology, and have been covered by previous meta-analyses^{2}. We believe these two parts of the literature are best analyzed separately. While laboratory studies on this topic are very useful and informative, it is not always clear how their findings translate to real-world behavior in the labor market. Field experiments that send out job applications with randomly assigned photographs vary appearance by design, but they typically record callbacks, a binary outcome that our rules exclude.

We registered the protocol of this review on OSF on April 21, 2026, before the database searches were run^{57} (https://doi.org/10.17605/OSF.IO/B3D7W). The review updates a previous version, which is deposited with the protocol as its Appendix A. Departures from the protocol are listed in Supplementary Table S30, and the registered analyses in Supplementary Table S32. Data and code are in our online appendix at meta-analysis.cz/beauty. The reporting follows the PRISMA 2020 statement^{58} and, for the search, PRISMA-S^{59}. Havranek et al.^{60} discuss reporting standards for meta-analyses in economics.

This review analyzes published and unpublished studies and collects no data from people, so it required no ethical approval. No statistical method was used to predetermine the sample size, which is the number of eligible studies the search identified.

An information specialist of the University of Amsterdam designed the database search with the review team and tested it against a reference set of known relevant studies. She ran it on May 12, 2026, in Web of Science Core Collection, Scopus, APA PsycInfo, MEDLINE ALL and Business Source Premier. Because that university has no access to EconLit, one of us (M.L.) searched it with the Business Source Premier string on May 14, 2026. The six databases, which replaced the Google Scholar search of the previous version, returned 22,897 records, 11,713 after deduplication (Extended Data Fig. 1; Supplementary Note 1 gives the strategies as run and the PRISMA-S checklist). For the gray literature we took the first 300 hits from IDEAS/RePEc and from SSRN on June 1, 2026, and screened them together with the reference lists of three reviews. Citation searching, backward through the reference lists of the studies included by then and forward in OpenAlex, yielded 7,526 new records, of which 1,731 went to screening under one rule: an appearance term in the title, an appearance and an outcome term in the abstract of a forward record, or a link to at least five included studies. We also screened the reports included in five earlier meta-analyses and added the studies of the previous version as a separate source.

Screening and coding were dual and independent, with the exceptions listed in Supplementary Table S2. Two screeners worked through the database records independently in ASReview LAB, which orders records by predicted relevance, and each stopped under a rule based on the SAFE procedure^{61} (Supplementary Table S30). The first screener assessed 2,361 records and the second 2,379, so 2,748 of the 11,713 database records were screened. A record went to full text if either screener included it. The screeners were assisted by AI suggestions to include or exclude records and made every decision. The 1,731 citation records were also screened independently by two people, and so were the full texts of 352 reports, with a third author deciding disagreements. As a measure of reliability, Cohen’s kappa is 0.82 on the 1,992 database records both screeners saw and 0.94 on the 352 full texts. Supplementary Table S2 shows by stage and source what two people assessed and whether independently.

A study is eligible if it uses data from a real-world professional or labor-market setting, measures the facial attractiveness of individuals and reports an outcome reflecting the person’s own earnings, productivity or closely related performance. Eligible measures of attractiveness are ratings of the face by other people, software scores and self-ratings. Binary outcomes are not eligible, and Supplementary Table S30 summarizes the operational rules. A study is excluded on reporting grounds only if neither a premium nor a correlation can be recovered with a measure of its uncertainty. That measure may come from a confidence interval, a test statistic or an exact p-value, and the coding rules also allow group means with standard deviations and sample sizes. Of the 67 studies of the previous version, 65 remain, because the outcomes of the other two (a match’s television audience, and loan interest rates and returns) are not eligible under these rules.

Of the 192 studies, 185 were found by the new search: 119 through the six databases and 66 through the other methods (Extended Data Fig. 1). The remaining 7 are studies of the previous version that the new search did not find, and we keep them. Supplementary Table S1 reports the main estimates for all studies, for the 185 studies found by the new search and for the database sample of 119 studies.

Two coders coded the new studies independently: the second coded the critical variables and, for a random fifth of the studies, all variables, without seeing the first coding. The critical variables are the estimate, its standard error, the sample size and the inputs of the conversion. Agreement is 99.3% on printed coefficients and 98.4% on their standard errors, and Cohen’s kappa over 47 categorical variables is 0.89. The studies of the previous version were checked against the articles by a second coder (kappa 0.87 over 35 categorical variables between the first coding and the checked values), and their estimates were converted anew (Supplementary Note 3 and Supplementary Table S7). A third author settled disagreements against the article, and Supplementary Table S2 gives the bases of these figures and what one person coded.

A study contributes a separate estimate for each coefficient that differs from its other coefficients in the rated group, occupation, raters, measure of attractiveness, outcome, estimator, control set or sample. Each row of the data records one reason for being a separate estimate (a split of the sample takes precedence where several apply), most often the gender of the person rated (1,268 of the 2,958 estimates; Supplementary Table S4). As registered, we also estimate the main results with one estimate per study and with equal weights for studies (Supplementary Table S4).

The beauty premium is the percentage change in earnings or productivity associated with a one-standard-deviation increase in rated attractiveness, holding the covariates of the primary regression constant. With a log outcome and a continuous rating, a coefficient β gives the premium $100[\exp(\beta SD_B)-1]$, where $SD_B$ is the within-study standard deviation of the rating. With an outcome in levels and mean Ȳ the premium is $100\beta SD_B/\bar{Y}$, and for a dummy or categorical contrast β is first divided by $\Delta_B$, the difference in mean rating between the groups compared. The standard error is rescaled with the coefficient (by the delta method for log outcomes), so a change of units preserves the magnitude of the t-statistic; when we reverse a contrast, we also reverse the sign of t. Correlations are partial correlations $t/\sqrt{t^2+df}$ from the regression t-statistic, with df the sample size less the number of parameters, or zero-order correlations reported by the studies, with standard error $\sqrt{(1-r^2)/df}$. Supplementary Note 2 gives every case, Supplementary Table S5 two worked examples, and Supplementary Table S31 the results without imputed inputs.

The data hold 2,958 estimates from 192 studies (Supplementary Table S3 and Supplementary Data 1), and 2,213 estimates from 138 studies can be expressed as a premium (Supplementary Fig. S1 shows them by study), so 54 studies enter only through correlations. The median study reports 8 estimates (interquartile range 3 to 20.5). Sample size, the number of observations used for an estimate, has a median of 1,565 across the premium estimates (interquartile range 428 to 3,351) and a mean of 18,719, pulled up by a few very large samples. To limit the influence of extreme values, we winsorize the premiums at their 1st and 99th percentiles, −21.25% and 37.67%, which changes 22 estimates on each side and moves the mean from 5.0% to 4.8%. Departing from the protocol, we winsorize the standard errors by the same rule (at 0.16 and 25.70 for the premiums), and we treat correlations and their standard errors in the same way. Otherwise the 22 premium estimates with the smallest standard errors, from five studies, would carry 95% of the weight in precision-weighted estimators. Supplementary Table S6 reports the registered version, with only the effects winsorized, and the results without winsorizing. The analysis file of the replication package carries both versions of each premium and standard error.

Figure 1 shows that the estimated coefficients are typically positive but not huge across countries, with the highest values in countries covered by one or two studies, such as Finland (two studies of politicians using one dataset). The figure does not suggest any systematic difference in the beauty premium across income levels.

Supplementary Table S8 and Figure 2 give a general overview of the heterogeneity in the literature, more fully explored in subsection 2.3. It does not seem to matter much how beauty is measured. Self-rated measures of beauty tend to be associated with smaller beauty premiums, but only a few studies use self-rating. Beauty penalties (comparisons of below-average and average looks) seem to be smaller than beauty premiums (above-average vs. average looks).

Regarding the measure of success, the response variable in primary studies, the estimates fall into two groups: those for earnings and those for (imperfect) measures of productivity. Productivity in this context can be measured as sales, research outcomes, study outcomes, electoral success, etc. On average, the mean beauty premium for earnings is similar to the mean premium for productivity, which is consistent with no or little taste-based discrimination by employers. Scientists and politicians seem to have relatively large beauty premiums in the raw data. The beauty premium is large for sex workers. Other data characteristics, such as interpersonal intensity and output measurability, do not show a clear pattern in the raw data (Table 2 compares them after correction).

Studies of sex workers form a small and clearly delimited subset of our database: four of the 138 studies with premium estimates and 55 of the 2,213 estimates. These papers rely on four distinct datasets (US and Canadian anonymous online escort reviews, an Ecuadorian HIV survey, a Mexican survey of sex workers and the Bangladesh BIDS/UNDP survey), and all relate client- or interviewer-rated attractiveness to transactional earnings.

Given their small number and distinctive institutional context, we treat these papers as a separate subsample and report their associations in dedicated robustness analyses, so that the estimates for the general labor market do not rest on this sector. Within this subsample, the middle half of the estimates lies between 10.7% and 17.5% per one-standard-deviation increase in attractiveness. Following Hamermesh^{1}, who highlighted sex work as an informative boundary case of the beauty-earnings relationship, we view these studies as theoretically valuable for understanding contexts in which beauty mechanically enters prices, while not interpreting them as representative of typical labor-market processes.

Regarding estimation characteristics, one subset of the literature stands out: the 525 estimates from 31 studies that control for an objective measure of cognitive ability, such as an IQ or test score, or use a quasi-experimental design. Of these, 519 have such a control and 6, from one study, a quasi-experimental design. We call the whole set estimates with a control for measured cognitive ability, as distinct from controls for perceived ability, as rated by the person or by others. The mean premium of the set is about half that of the other estimates (Supplementary Table S22), and the difference survives correction for publication bias and model uncertainty.

### 4.2 | Publication Bias

We estimate the total and subgroup mean beauty premiums corrected for publication bias using robust Bayesian meta-analysis (RoBMA)^{16–19}. We fit the models in RoBMA 4.1.1 and treat a fit as converged when every monitored parameter has an R-hat below 1.05 and a bulk and a tail effective sample size of at least 300, except inclusion indicators that almost never change state (Supplementary Table S28 and Supplementary Data 2). RoBMA applies Bayesian model averaging to account for model uncertainty (i.e., the presence vs. absence of the effect, heterogeneity, and publication bias) and incorporates multiple publication bias adjustment techniques. It combines a set of six selection models (accounting for different forms of selection on statistical significance and direction of the effect) and separate PET and PEESE models (to account for “small-study effects”). Bayesian model averaging allows RoBMA to place more weight on models that predict the data well, which makes it more robust to model misspecification, and to evaluate directly the evidence for the presence vs. absence of the effect, heterogeneity, and publication bias via Bayes factors.

As such, we can distinguish the absence of evidence from the evidence of absence, even though both correspond to non-significant p-values in a classical analysis. Since the meta-analysis is performed on regression coefficients (that is, non-standardized effect-size estimates), we matched the scale of the default prior distributions specified in Bartoš et al.^{17,18} to the unit-information prior scale described in Mulder and van Aert^{62}. We estimate this scale as the median of the standard error times the square root of the sample size across the premium estimates, S = 86.11. We use the following priors: µ ∼ Normal(0, S/2), τ ∼ Inverse-Gamma(1, 0.15 S/2) and Normal(0, S/8) for each moderator contrast. Supplementary Note 6 and Supplementary Tables S26 and S27 report other prior scales and the default priors of the RoBMA package, and Supplementary Fig. S6 shows the prior and the posterior of the mean premium with the control.

Each RoBMA subgroup estimate in Table 2 comes from a three-level meta-regression on the premium estimates of its sample. The subgroup variable enters as mean-difference contrasts under a multivariate normal prior with standard deviation S/8, and the level means are computed as estimated marginal means. The subgroup variable is always in the model. Table 2 reports the level means given that a premium exists, with Savage-Dickey Bayes factors for the difference between two levels in Supplementary Table S19. Supplementary Note 5 and Supplementary Table S20 give the means averaged over models with and without the subgroup variable. For premiums with a control for measured cognitive ability, the models gain two terms with treatment contrasts and the same prior, one for estimates without such a control and one for sex workers (the sex-work term). The intercept is then the mean premium with the control outside sex work. The sex-work term is left out in the sample without sex workers, and the control term in samples restricted to estimates with the control. The main adjusted model and its version with any cognitive control, measured or perceived, average over models with and without a premium, while the other adjusted fits assume that a premium exists and give no Bayes factor for the effect. The Bayes factor for a premium depends on the sample, the definition of the control and the priors: it is 0.62 in the main adjusted model, 4.9 in the subsample with an objective cognitive control or a quasi-experimental design, 9.0 with any cognitive control under the default priors of the RoBMA package (0.57 with the measured control under the same priors), and between 0.44 and 1.7 as the prior of the effect is rescaled (Table 4, Part 3; Supplementary Note 6; Supplementary Tables S12, S26 and S27). This is why we say that the evidence does not settle whether a premium remains.

The selection models included in RoBMA are built for publication bias and not for p-hacking, which we address with the right-truncated meta-analysis (RTMA) approach^{22}. RTMA assumes that p-hacking produces positive, statistically significant estimates and leaves the other estimates undistorted. It therefore uses only the estimates that are not both positive and significant at the 5% level and fits to them a random-effects model that is right-truncated at the significance threshold. We report the posterior mean of the corrected effect. RTMA treats the estimates as independent, which narrows its interval, and it assumes that the estimates it uses are reported whatever their sign. In three-level RoBMA, negative estimates are less than half as likely to be reported as insignificant positive ones, which may be why RTMA shows no correction in these data. We therefore do not treat its estimate as informative.

Because some productivity measures (e.g. citations, votes, tips) have no natural percentage interpretation, we also use standardized effect sizes. In this specification, we convert the 1,573 estimates that allow it (111 studies) to represent the standard deviation change in earnings or productivity associated with a one-standard-deviation increase in beauty. After correction for publication bias the standardized premium is 0.070 standard deviations in three-level RoBMA and 0.028 in simple RoBMA (Part 2 of Table 1). More details on related robustness checks (standardized outcome and objectively measured ability) are available in Supplementary Table S12.

Specifications in Supplementary Table S11 present statistical tests of funnel plot asymmetry^{63,64}. A simple OLS regression of the estimates on their standard errors finds a positive but imprecise slope (0.19, p = 0.31). The intercept in the regression can be interpreted as the estimated beauty premium conditional on maximum precision (and therefore no publication bias or other small-study effects), the top of the funnel, and thus the mean estimate corrected for publication bias^{65}. We obtain a value of 4.0%, against the uncorrected mean of 4.8%. The corrected mean is 3.9% when we add a separate intercept for each study (study fixed effects). This within-study estimator captures only decisions within studies, and can thus be interpreted as capturing p-hacking rather than strictly publication bias^{22}. Publication bias, narrowly defined, is captured by the between-study estimator (between effects), which corresponds to selection across studies. The between-effects estimate for the corrected beauty premium is 4.1%, and the slope on the standard error, positive but imprecise within studies, is larger and significant between them (0.42, p = 0.009). Note that techniques based on the funnel plot, unlike most other methods reported below, are less sensitive to p-hacking of the reported point estimates: even if estimates are artificially large to offset large standard errors, funnel-based techniques are less affected because they rest on the most precise estimates.

But, in contrast to the common meta-analysis assumption employed in the above-mentioned funnel asymmetry tests, in the literature on the beauty premium some of the correlation between estimates and standard errors can plausibly be unrelated to publication bias. First, Keane and Neal^{20} show that for IV estimates the correlation arises by construction. Second, some method choices can influence both estimates and standard errors. For example, compared to OLS, IV estimates can bring larger point estimates (because they address attenuation bias) but also larger standard errors (because they use only the variation in beauty that the instrument explains). Third, if researchers p-hack standard errors (e.g. by changes in clustering), the correlation resulting from this form of p-hacking is not associated with any bias in the mean reported estimate, and funnel asymmetry tests introduce a downward bias that did not exist before.

In other words, we face a classical endogeneity problem in our meta-analysis specifications. Irsova et al.^{21} present a simple solution: the meta-analysis instrumental variable estimator (MAIVE). MAIVE uses the inverse of the sample size of the primary study as an instrument for the reported variance, the squared standard error. While it does not completely eliminate the endogeneity problem, it alleviates it: researchers find it more difficult to artificially increase sample size than to artificially decrease the standard error; the problem identified by Keane and Neal^{20} does not apply to sample size; and the choice of methods (such as IV vs. OLS) is often unrelated to sample size. We run MAIVE with a first stage in logs, weights from the instrumented variance, the PET-PEESE rule and a wild cluster bootstrap-t interval by study. In these data the instrument is weak (first-stage F = 8.55), so the estimate in Table 1, 8.5% (95% CI −16.6 to 34.8), carries little information.

Table 1 also reports precision-weighted estimators. PET-PEESE is one conditional procedure^{55}: it reports the PEESE intercept when the PET intercept differs from zero at the 5% level, and the PET intercept otherwise. In Table 1 its inputs are premiums and standard errors winsorized at the 1st and 99th percentiles, inverse-variance weights and standard errors clustered by study, and with a PET p-value of 0.19 it reports the PET branch, 3.9% (95% CI −1.9 to 9.7). Supplementary Table S6 reports the estimator under the registered version of the winsorizing and without winsorizing, and Supplementary Table S13 without each of the very precise studies. The nonlinear techniques relax the assumption that publication bias is a linear function of the standard error but allow no p-hacking, with the exception of RTMA. Their corrected means range from 0.9% for the selection model of Andrews and Kasy^{54} to 5.1% for RTMA. A specification test of the selection model finds that estimates and standard errors remain correlated after the correction in logs of the positive estimates but not in levels (Supplementary Table S15). For tests of signed coefficients, p-values are two-sided; the omnibus Wald tests in the Supplementary Information use the upper tail of the F distribution.

In Panel (a) of Figure 3, the winsorized mean indicates a 4.8% increase in earnings or productivity associated with a one-standard-deviation increase in beauty—from the 50th to the 84th percentile if ratings are normally distributed. The funnel plot of Panel (b) indicates that small or negative imprecise estimates are less likely to be reported than similarly imprecise but large and positive ones (Supplementary Fig. S2 shows two further funnels).

In windows of 0.2 to 0.5 around zero, positive t-statistics in Panel (c) outnumber negative ones, which is again consistent with publication bias. At 1.96 no window shows a significant excess, and at 2.58 the counts above and below are about equal, so the caliper tests in Supplementary Table S10 suggest that publication bias is mainly driven by the preference for positive estimates, while the preference for statistically significant estimates plays a less important part.

Panel (d) is a meta-analytic z -curve^{66} of the winsorized values (winsorizing changes the significance of nine estimates). The posterior predictive distribution from the three-level model without bias terms puts too little mass on small and moderate positive z -statistics, significant or not, and too much on negative and on very large ones: the fit is poor. In contrast, three-level RoBMA captures the jump at zero and gives a better, though not perfect, description of the data. In three-level RoBMA every retained posterior draw includes publication bias, and all the weight of the bias models falls on the selection models. The expected discovery rate is 0.49 (95% CrI 0.45 to 0.52), close to the observed share of significant estimates in the model’s data, 0.48, and the model estimates that 1,407 estimates went unreported (95% CrI 957 to 1,967).

For correlations we fit three-level RoBMA with the same priors, scaled to correlations with S = 1.005, on the winsorized correlations and their standard errors (Table 1, Part 3). The adjusted model adds the control and sex-work terms on the partial correlations and assumes that an association exists (Table 4, Part 3). Supplementary Table S16 reports partial and zero-order correlations apart, the same models on Fisher’s z and the frequentist estimators, and Supplementary Table S17 reports frequentist three-level estimates by subgroup.

### 4.3 | Heterogeneity

The variables reflecting estimation context and used in Bayesian model averaging are defined and summarized in Supplementary Table S23. Only a few estimates use self-rating (2.5%) or computer algorithms (13%) to generate beauty ratings; most rely on interviewers (46%) or humans evaluating photos (38%). About 14% of the studies (12% of the estimates) focus explicitly on beauty penalty as opposed to beauty premium; we reverse the sign of these contrasts, so that positive values favor better looks. Most estimates (59%) concern earnings, while the rest rely on various, though often imperfect, proxies for productivity. A substantial number of studies (48 of 138) find a way to control for a proxy for cognitive ability, measured or perceived. Most studies in our sample are published in peer-reviewed journals (118 of 138). Supplementary Table S9 gives the coverage of the gender, age and race of the people rated and of the raters’ gender.

We proxy cultural differences in the value of appearance by the share of household consumption allocated to personal care (OECD and Eurostat), which records what people spend and not what they report in surveys. Interpersonal intensity and output measurability are indices built from O*NET, the US database of occupations, and we use them to test whether reported premiums vary with interaction demands or with how readily output can be measured.

After excluding baseline categories, we are left with 34 explanatory variables, too many to include in one regression without losing precision. As Steel^{27} notes, the natural response to such model uncertainty is Bayesian model averaging (BMA). BMA exploits the Markov chain Monte Carlo algorithm^{67} which allows us to avoid estimating all the $2^{34}$ potential models and to concentrate on the most important portion of the model mass. For our baseline estimation we choose the unit information prior recommended by Eicher et al.^{26}, which gives the prior that each coefficient is zero the same weight as one data point. As registered, we use the dilution model prior developed by George^{28}, which scales a uniform prior with the determinant of the regressors’ correlation matrix and so discounts models with substantial collinearity. For each variable, the posterior inclusion probability (PIP) is the sum of the posterior probabilities of the models that include it.

Table 4 reports implied beauty premiums for the full sample and key subgroups, conditional on three main adjustments: (i) correction for publication bias, (ii) inclusion of an objective cognitive control or use of a quasi-experimental design, and (iii) exclusion of occupations involving sex work. The last adjustment is not applied to the sex-worker subgroup. In addition, implied beauty premiums based on Bayesian model averaging (BMA; Parts 1 and 2) are calculated as fitted values in which beauty is software-rated and the number of raters is at its maximum. Other study characteristics (output measurability and data year) are set to their maximum observed values in the sample, and the number of citations to its median, because citations result from a study and are not part of its design. Their intervals are frequentist approximations based on the study-clustered standard error of the same fitted value in a regression on the variables that the stepwise regression of Table 3 retains, together with the variable that defines a subgroup, estimated on all premium estimates for which these variables are coded. The stepwise row of Table 4 is this regression’s own fitted value. Due to collinearity issues, not all subgroups can be included in BMA.

Part 3 of Table 4 comes from three-level RoBMA with the two adjustment terms of subsection 4.2, evaluated for estimates with the control outside sex work, and Supplementary Table S18 adds further variants of this model and its subgroup means. The three-level model lets estimates from one study share a study-level effect, and Supplementary Table S14 reports models that also allow correlated sampling errors. The occupation rows of Part 4 and the occupation-weighted estimate are frequentist. They come from a three-level meta-regression of the premium estimates on 13 occupation groups, coded so that the intercept is the unweighted mean of the group means, with the two adjustment terms, the standard error as a regressor (PET) and standard errors clustered by study (CR2). The group means are predictions at a standard error of zero for estimates with the control outside sex work, with one control term common to all groups. The same model and its industry analogue give the occupation and industry means of Table 2, evaluated there at the sample share of estimates without the control. We weight the groups that have a US employment figure by their shares in the Occupational Employment and Wage Statistics^{68} of May 2025, together 19% of employment, and assign the rest of employment the unweighted mean of the 13 group means. Legislators have no figure in the national table of May 2025, so the politicians take their share from the table^{69} of May 2023. The conditional rule of PET-PEESE keeps PET, because the PET estimate of the weighted mean does not differ significantly from zero (p = 0.20). We use a frequentist model here because the occupation model of three-level RoBMA did not converge under our priors (Supplementary Table S28). The occupation-weighted estimate is not part of the registered protocol, and we compute it, as in the previous version of this review, because the occupations studied in the beauty literature are not representative of employment.

In the Supplementary Information we report robustness checks that employ different priors for BMA and that use a subsample of reported estimates without beauty penalties (Supplementary Table S25 and Supplementary Figs S4 and S5). Our main results are not affected by these changes. Supplementary Table S31 collects the analysis choices of the paper with the result under each alternative. Its last rows report a check that AI tools ran after the data set was closed, under which the occupation-weighted premium would be 1.60% rather than 1.73%.

### 4.4 | Use of AI Tools

AI tools assisted the team. In the data collection they suggested inclusion or exclusion of database, gray-literature and citation records, extracted reference lists, suggested first full-text assessments, flagged reports in the earlier meta-analyses for a recheck, made a first data extraction of the new studies, reread the articles behind coding disagreements and audited the final dataset. Team members checked every suggestion and made all decisions. The tools also assisted with the analysis code, including the code behind the tables and figures, and with editing the text. The tools were Claude models in Claude Code (Anthropic), GPT models (OpenAI) and ASReview LAB. The authors checked all AI edits and are responsible for the content of this article.

## Data Availability

The data are deposited in the OSF project of this review^{70} (https://doi.org/10.17605/OSF.IO/UVTYX) under a CC BY 4.0 license. The deposit holds the dataset of 2,958 estimates from 192 studies with its codebook (codebook_v2.xlsx), the search strategies as run, the search and screening records, the coding reliability records and the list of departures from the protocol in search, screening, eligibility and coding. The replication package in the same project adds the analysis file and the list of the 11,713 database records with their screening status. The same files are available in our online appendix at meta-analysis.cz/beauty. The full texts of the primary studies are not redistributed because of copyright.

## Code Availability

The code is part of the replication package in the same OSF project^{70} (https://doi.org/10.17605/OSF.IO/UVTYX), under the MIT license. The package is also available in our online appendix at meta-analysis.cz/beauty. It runs in R with pinned package versions and rebuilds the tables and figures of the paper from the deposited data and the stored results of the slowest estimators. The full fitted RoBMA objects, tens of gigabytes with every saved chain, are too large to deposit and are available from the authors.

## Acknowledgments

We are grateful to Henrik Jordahl, Andrew Leigh, and Panu Poutvaara for kindly sharing additional statistics on top of their published datasets. We thank seminar and conference participants at Charles University, University of Canterbury, University of Augsburg, Victoria University of Wellington, University of Piraeus, and Chemnitz University of Technology for useful comments that helped us improve the paper. We thank Janneke Staaks, who developed the database search strategy in consultation with us and ran it in five of the six databases, and the Systematic Review Support team of the University Library, University of Amsterdam. Computational resources were provided by the e-INFRA CZ project (ID:90254), supported by the Ministry of Education, Youth and Sports of the Czech Republic.

## Funding Statement

Z.I., T.H., M.L. and F.B. disclose support for the research of this work from the Czech Science Foundation [grant number 23-05227M]. K.B. discloses support for the research of this work from the Czech Science Foundation [grant number 24-11583S]. The funders had no role in study design, data collection and analysis, decision to publish or preparation of the manuscript.

## Author Contributions Statement

Z.I. and T.H. proposed the research idea. M.L. led the new search, screening and data collection, wrote and registered the protocol, built the screening and extraction workflow and the dataset with its documentation, and reviewed the manuscript. K.B. collected data for the previous version of the review, screened records and assessed full texts as the second screener, coded the new studies as the second coder and checked the coding of the previous version against the articles. Z.I. collected and coded the data of the previous version, screened citation records and the reports included in earlier meta-analyses, and resolved disagreements in screening and coding. F.B. helped recruit the information specialist, reviewed the protocol and estimated part of the RoBMA models on a computing cluster. T.H. performed the analysis and interpreted the results, with assistance from Z.I. and K.B., and wrote the paper, with assistance from Z.I. and F.B.

## Competing Interests Statement

The authors declare no competing interests.

## 5 | Tables and Figures

ALT 1. Scatter plot of study medians by year and box plots of premiums by country or region.

FIGURE 1. Reported beauty premiums across studies and countries
Notes: Premiums are shown before winsorizing, as the percentage change in earnings or productivity associated with a one-standard-deviation increase in beauty. Panel (a) plots the median premium of each of the 138 studies that report premiums against the median year of its data. The radius of each circle grows linearly with the logarithm of the study’s median number of observations (key in the panel). The largest circle is one of the three very precise studies examined in Supplementary Table S13. In both panels, the solid line marks the winsorized mean premium, 4.8%, the mean used in the text, and the dashed line marks zero. In Panel (b), box plots of the premium estimates for the 25 countries and regions are ordered by GDP per capita in 2023 at purchasing-power parity (World Bank; IMF for Taiwan), lowest at the top. Column n gives the number of premium estimates per country or region. Boxes span the interquartile range around the median, and whiskers reach the most extreme estimates within 1.5 times that range. Panel (b) is drawn between the 1st and 99th percentiles of the premium, the cutoffs of the winsorizing; outside lie 44 of the 2,213 estimates, and the boxes are computed on all estimates.

ALT 2. Distributions of reported premiums by measurement, method, occupation, controls and job characteristics.

FIGURE 2. Selected patterns in the literature
Notes: Premiums are shown before winsorizing, as the percentage change in earnings or productivity associated with a one-standard-deviation increase in beauty. Panels (a) and (c) show kernel densities of the premium estimates by category. Panels (b) and (d) show one kernel density per category on its own baseline, with the density for sex workers in red; the bar at the lower right marks a density of 0.1 and has the same height in both panels. Panels (e) to (h) are histograms in which the categories are stacked. Panel (c) draws no curve for the six quasi-experimental estimates, which come from one study (Supplementary Table S8). Panel (d) shows ten occupations as coded in the data; in Table 2 and Table 4 lawyers are part of Other occupations. Panel (e) splits the estimates by whether the regression controls for objectively measured cognitive ability (or uses a quasi-experimental design), for non-cognitive skills, for both or for neither. Panel (f) splits them by the gender of the rated, and Panels (g) and (h) by the interpersonal intensity and the output measurability of the occupation (Supplementary Table S29). The solid vertical line marks the winsorized mean premium and the dashed line zero. The horizontal axes run between the 1st and 99th percentiles of the premium, as in Figure 1(b), and the densities and histograms are computed on all estimates. Summary statistics by category are in Supplementary Table S8.

ALT 3. Distributions of premiums and test statistics, a funnel plot and a comparison with fitted z-statistic densities.

FIGURE 3. Visual diagnostics of publication bias and p-hacking
Notes: Panels (a) to (c) use the 2,213 premium estimates before winsorizing; premiums are in percent per standard deviation of beauty. In Panels (a) and (b), the solid line marks the winsorized mean premium, 4.8%, and the dashed line zero. Panel (b) plots the standard error, on a reversed axis, against the premium; gray contours mark where an estimate differs from zero at p = 0.10, 0.05 and 0.01, and crosses mark the estimates for sex workers. Panel (c) shows the t-statistic of each estimate, the premium over its standard error, with a kernel density in black, dashed lines at 0, 1.96 and 2.58, and the bins on either side of each line in red. The caliper tests are in Supplementary Table S10. Panel (d) is the meta-analytic z -curve^{66} of the winsorized premiums and standard errors to which the models are fitted: bars show the observed z -statistics, curves the posterior mean densities implied by the three-level random-effects model (black, dashed) and by three-level RoBMA (blue), with pointwise 95% credible bands in gray and blue, and dashed lines mark 0, ±1.645 and ±1.96. Large positive estimates are more common among the imprecise estimates in Panel (b), and three-level RoBMA captures the jump at zero in Panel (d). Panels (a) and (b) are drawn between the 1st and 99th percentiles of the premium, the cutoffs of the winsorizing, Panel (b) up to the 99th percentile of the standard error, and Panels (c) and (d) from −5 to 10. Outside these windows lie 44, 55, 50 and 48 estimates in Panels (a) to (d), all of which enter the analysis.

TABLE 1. Mean beauty premium after correction for publication bias
| Part 1. Full sample | RoBMA | RoBMA | RoBMA | RoBMA |
| --- | --- | --- | --- | --- |
|  | (3lvl, no bias terms) | (3lvl) | (3lvl, data source) | (simple) |
| Mean (%) | 5.13 | 4.01 | 3.86 | 0.05 |
| 95% interval | [4.07, 6.21] | [2.85, 5.17] | [2.51, 5.25] | [0.00, 0.85] |
| Heterogeneity SD | 6.56 | 6.92 | 7.49 | 6.48 |
| 95% prediction interval | [−7.81, 18.08] | [−9.64, 17.64] | [−10.93, 18.63] | [−12.61, 12.79] |
| Clusters | 138 | 138 | 110 | – |
| Estimates | 2,213 | 2,213 | 2,213 | 2,213 |
|  | Selection model | PET-PEESE | MAIVE | RTMA |
| Mean (%) | 0.92 | 3.89 | 8.48 | 5.06 |
| 95% interval | [0.12, 1.72] | [−1.93, 9.70] | [−16.60, 34.81] | [4.19, 6.12] |
| Clusters | 138 | 138 | 138 | – |
| Estimates | 2,213 | 2,213 | 2,213 | 2,213 |
| Part 2. Subsamples | Without sex workers (%) |  | Standardized outcome (SD units) |  |
|  | RoBMA (3lvl) | RoBMA (simple) | RoBMA (3lvl) | RoBMA (simple) |
| Mean | 3.72 | 0.02 | 0.070 | 0.028 |
| 95% interval | [2.60, 4.86] | [0.00, 0.17] | [0.050, 0.089] | [0.021, 0.034] |
| Clusters | 134 | – | 111 | – |
| Estimates | 2,158 | 2,158 | 1,573 | 1,573 |
|  | Objective cognitive control or quasi-experiment (%) |  |  |  |
|  | RoBMA (3lvl) | RoBMA (simple) |  |  |
| Mean | 1.75 | 0.00 |  |  |
| 95% interval | [0.00, 3.30] | [0.00, 0.00] |  |  |
| Clusters | 31 | – |  |  |
| Estimates | 525 | 525 |  |  |
| Part 3. Correlations | RoBMA | RoBMA | RoBMA |  |
|  | (3lvl, no bias terms) | (3lvl) | (simple) |  |
| Mean (correlation) | 0.088 | 0.081 | 0.017 |  |
| 95% interval | [0.074, 0.102] | [0.062, 0.097] | [0.012, 0.021] |  |
| Heterogeneity SD | 0.098 | 0.098 | 0.063 |  |
| 95% prediction interval | [−0.104, 0.280] | [−0.112, 0.275] | [−0.106, 0.140] |  |
| Clusters | 192 | 192 | – |  |
| Estimates | 2,958 | 2,958 | 2,958 |  |
Notes: Premiums are in percent per standard deviation (SD) of beauty and the standardized outcome in SDs of the outcome. RoBMA is robust Bayesian meta-analysis^{16–19}, which averages over selection models and PET and PEESE models. RoBMA (3lvl), its three-level form, allows for dependence between estimates from the same study or, in the third column of Part 1, the same data source, such as one survey, and the first column of Part 1 drops its bias terms. RoBMA means are averages over models with and without a premium, so they are pulled toward zero and a 95% credible interval may start or end exactly at zero. Heterogeneity SD is the total SD of true premiums, and the 95% prediction interval the range expected for a new one. PET-PEESE^{55} takes the intercept of a regression of the premiums on their standard errors (PET) or on their variances (PEESE), with inverse-variance weights, premiums and standard errors winsorized at the 1st and 99th percentiles, and standard errors clustered by study; with a PET p-value of 0.19 it reports PET. MAIVE, the meta-analysis instrumental variable estimator^{21}, has a wild cluster bootstrap-t interval by study. RTMA, right-truncated meta-analysis^{22}, reports the posterior mean, and the selection model is that of Andrews and Kasy^{54}. MAIVE and RTMA, unlike RoBMA, allow for forms of p-hacking, but neither is informative in these data: MAIVE has a weak instrument (first-stage F -statistic 8.55), and RTMA assumes that estimates other than positive significant ones are reported whatever their sign and treats the estimates as independent, which narrows its interval (Methods). Intervals are 95% credible intervals for RoBMA and RTMA, and otherwise 95% confidence intervals clustered by study. In Part 2, the estimates with an objective cognitive control or from a quasi-experimental design make up restriction (iv) of the registered protocol. Part 3 uses all correlations, most of them partial (Supplementary Note 4). Clusters are studies, or data sources where stated; a dash marks a model without clusters. Supplementary Tables S6, S11, S12 and S28 give other versions and estimators and the convergence of the fits.

TABLE 2. Bias-corrected beauty premiums by subgroup
|  | Estimates | Studies | Mean (%) | 95% interval |
| --- | --- | --- | --- | --- |
| Industry (frequentist three-level model, 95% confidence intervals) |  |  |  |  |
| Customer services | 101 | 10 | 2.95 | 0.21, 5.69 |
| Education | 390 | 24 | 1.94 | 0.30, 3.57 |
| Financial services | 70 | 10 | 4.55 | −2.60, 11.71 |
| Live streaming | 23 | 5 | 8.40 | −22.81, 39.61 |
| Multiple industries | 1,191 | 53 | 3.44 | 1.86, 5.02 |
| Other industries | 134 | 15 | 2.25 | −1.88, 6.38 |
| Political office | 160 | 17 | 4.80 | 1.62, 7.99 |
| Professional sports | 58 | 9 | 0.21 | −9.37, 9.79 |
| Scientific research | 86 | 5 | 7.39 | −3.82, 18.61 |
| Sex workers | 55 | 4 | 12.29 | 7.38, 17.19 |
| Occupation (frequentist three-level model, 95% confidence intervals) |  |  |  |  |
| Accountants and auditors | 21 | 3 | 0.61 | −3.63, 4.85 |
| Athletes | 46 | 8 | 2.28 | −7.68, 12.24 |
| Entrepreneurs | 67 | 5 | 4.85 | −12.73, 22.44 |
| Executives and managers | 95 | 12 | 4.64 | 1.44, 7.84 |
| Financial analysts | 38 | 4 | −3.21 | −15.21, 8.79 |
| General population | 990 | 42 | 3.99 | 2.47, 5.50 |
| Other occupations | 219 | 16 | 0.30 | −3.61, 4.22 |
| Salespeople | 51 | 7 | 3.49 | −0.65, 7.63 |
| Students | 254 | 11 | 1.49 | −0.28, 3.26 |
| Teachers | 163 | 14 | 2.80 | −1.29, 6.88 |
| Three-level RoBMA, given a premium (95% credible intervals) |  |  |  |  |
| Gender of the rated |  |  |  |  |
| Women | 742 | 80 | 3.42 | 2.20, 4.62 |
| Men | 704 | 78 | 4.38 | 3.18, 5.58 |
| Both | 765 | 83 | 3.95 | 2.76, 5.13 |
| Age of the rated |  |  |  |  |
| Under 30 | 880 | 41 | 2.38 | 0.57, 4.21 |
| 30 to 49 | 789 | 47 | 4.22 | 2.71, 5.73 |
| 50 and over | 207 | 22 | 4.12 | 2.33, 5.93 |
| Age not reported | 337 | 34 | 5.68 | 3.32, 7.97 |
| Degree of customer contact |  |  |  |  |
| No customer contact | 440 | 31 | 2.16 | 0.62, 3.68 |
| Some customer contact | 1,078 | 46 | 3.80 | 2.20, 5.29 |
| Direct customer contact | 695 | 70 | 4.99 | 3.65, 6.38 |
| Measurability of output |  |  |  |  |
| Low output measurability | 212 | 14 | −2.02 | −4.12, 0.02 |
| Mid output measurability | 339 | 27 | 5.33 | 3.31, 7.35 |
| High output measurability | 1,662 | 109 | 4.70 | 3.40, 5.99 |
| Intensity of interpersonal interaction |  |  |  |  |
| Low interpersonal intensity | 182 | 18 | 2.04 | 0.04, 4.05 |
| Mid interpersonal intensity | 1,134 | 56 | 3.92 | 2.56, 5.29 |
| High interpersonal intensity | 897 | 78 | 4.34 | 3.03, 5.63 |
| Cognitive and non-cognitive skill controls |  |  |  |  |
| No skill control | 1,293 | 104 | 5.09 | 3.96, 6.24 |
| Cognitive skill control only | 384 | 32 | 2.92 | 1.61, 4.24 |
| Non-cognitive skill control only | 298 | 21 | 1.90 | 0.54, 3.28 |
| Both skill controls | 238 | 22 | 1.83 | 0.41, 3.26 |
| Objectively measured cognitive skill control |  |  |  |  |
| Objective cognitive control only | 334 | 21 | 2.44 | 1.17, 3.70 |
| Objective cognitive and non-cognitive control | 185 | 15 | 1.55 | 0.24, 2.85 |
| Output type |  |  |  |  |
| Earnings | 1,309 | 70 | 4.53 | 3.17, 5.89 |
| Productivity | 904 | 74 | 3.53 | 2.23, 4.88 |
Notes: The table reports the mean beauty premium in each category after correction for publication bias, in percent per standard deviation of beauty. Each block is a separate model on the estimates coded for that dimension, with one indicator per category. Subgroup means need not average to the overall mean, which uses all estimates. Outside the industry and occupation blocks, the rows come from three-level robust Bayesian meta-analysis (RoBMA)^{16–19} and report the posterior mean and 95% credible interval given that a premium exists. The industry and occupation blocks come from the frequentist three-level PET (precision-effect test) model of the occupation-weighted estimate and its industry analogue (Methods), evaluated at a standard error of zero and at the sample share of estimates without the control, with 95% confidence intervals clustered by study. Occupations that coincide with an industry, such as politicians in political office, are listed under the industry. The sex-worker row is the mean of the row Other industries plus the sex-work term of the model, and its estimates are also counted under Other industries. Age of the rated is the mean age of the sample. Two estimates have no coded gender of the rated. Supplementary Table S29 defines the categories, and Supplementary Tables S19 to S21 and S33 give the comparisons between categories, the averaged estimates and the simple RoBMA.

ALT 4. Model probabilities and the sign and inclusion of each characteristic in the Bayesian model averaging results.

FIGURE 4. Model inclusion across the posterior model space in Bayesian model averaging
Notes: The figure shows Bayesian model averaging of the 1,876 premium estimates from 104 studies on 34 study characteristics, with the unit-information prior and the registered dilution model prior. On the vertical axis, covariates are ranked by their posterior inclusion probabilities, from the highest at the top to the lowest at the bottom. Variables near the top are therefore most strongly associated with variation in the reported beauty premiums. The horizontal axis shows the cumulative posterior model probability, with models on the left having the highest posterior probability. Each column is one model, as wide as its posterior probability; the ticks mark the boundaries between models. Dark blue (darker in grayscale) indicates a positive estimated association for the corresponding covariate; orange (lighter in grayscale) indicates a negative association; white indicates that the covariate is not included in the model. Rated: men and Rated: women mark estimates for men or women only, against mixed samples. Numerical results are reported in Table 3. OLS = ordinary least squares. IV = instrumental variables. All variables are described in Supplementary Table S23, and the diagnostics are in Supplementary Table S24 and Supplementary Fig. S3.

TABLE 3. Contextual characteristics associated with variation in reported beauty premiums
| Response variable: Beauty premium (%) | Bayesian model averaging (baseline model) |  |  | Stepwise regression (frequentist check) |  |  |
| --- | --- | --- | --- | --- | --- | --- |
|  | P. mean | P. SD | PIP | Coef. | SE | p-value |
| Constant | −6.933 | – | 1.00 | 4.979 | 0.935 | < 0.001 |
| Standard error | 0.428 | 0.043 | 1.00 | 0.403 | 0.178 | 0.03 |
| Measurement of beauty |  |  |  |  |  |  |
| Interviewer-rated beauty | 0.847 | 0.957 | 0.50 |  |  |  |
| Photo-rated beauty | −0.086 | 0.316 | 0.09 |  |  |  |
| Software-rated beauty | 0.003 | 0.112 | 0.02 |  |  |  |
| Dummy beauty | −0.513 | 0.772 | 0.34 |  |  |  |
| Beauty penalty | −2.432 | 0.479 | 1.00 | −2.322 | 0.995 | 0.02 |
| Number of raters | −0.004 | 0.036 | 0.03 |  |  |  |
| Measurement of success |  |  |  |  |  |  |
| Earnings | 1.658 | 0.971 | 0.79 |  |  |  |
| Study outcomes | −0.284 | 0.767 | 0.14 |  |  |  |
| Teaching & research outcomes | 2.299 | 1.292 | 0.82 |  |  |  |
| Athletic success | 0.182 | 0.881 | 0.06 |  |  |  |
| Electoral success | 4.478 | 1.064 | 1.00 |  |  |  |
| Data characteristics |  |  |  |  |  |  |
| Rated: men | 1.442 | 0.343 | 1.00 | 1.132 | 0.498 | 0.03 |
| Rated: women | 0.020 | 0.130 | 0.03 |  |  |  |
| Age of the rated | 0.000 | 0.139 | 0.02 |  |  |  |
| High-skilled workers | −0.004 | 0.107 | 0.02 |  |  |  |
| Sex workers | 7.719 | 1.028 | 1.00 | 8.254 | 1.005 | < 0.001 |
| Interpersonal intensity | −0.164 | 0.617 | 0.08 |  |  |  |
| Output measurability | 0.000 | 0.208 | 0.02 |  |  |  |
| Beauty spending | 0.653 | 0.129 | 1.00 |  |  |  |
| Western culture | 0.000 | 0.071 | 0.01 |  |  |  |
| Panel data | −0.014 | 0.104 | 0.03 |  |  |  |
| Data year | 1.864 | 0.349 | 1.00 |  |  |  |
| Estimation technique |  |  |  |  |  |  |
| OLS method | −0.304 | 0.579 | 0.25 |  |  |  |
| IV method | −0.016 | 0.195 | 0.02 |  |  |  |
| Age control | 0.012 | 0.123 | 0.02 |  |  |  |
| Education control | −1.456 | 0.462 | 0.97 |  |  |  |
| Ethnicity control | −1.764 | 0.393 | 1.00 | −2.606 | 0.840 | 0.002 |
| Objective cognitive control or quasi-experiment | −1.421 | 0.643 | 0.89 | −2.812 | 0.987 | 0.005 |
| Non-cognitive skill control | −0.014 | 0.105 | 0.03 |  |  |  |
| Physicality control | 0.384 | 0.548 | 0.38 |  |  |  |
| Publication characteristics |  |  |  |  |  |  |
| Published study | −2.606 | 0.621 | 1.00 |  |  |  |
| Impact factor | 0.001 | 0.011 | 0.02 |  |  |  |
| Citations | 1.019 | 0.233 | 0.99 |  |  |  |
| Studies | 104 |  |  | 104 |  |  |
| Estimates | 1,876 |  |  | 1,876 |  |  |
Notes: The posterior mean in BMA is the model-averaged regression coefficient on the corresponding study characteristic. BMA = Bayesian model averaging, P. mean = posterior mean, P. SD = posterior standard deviation, PIP = posterior inclusion probability, SE = standard error. BMA uses the 1,876 premium estimates from 104 studies for which every variable is coded, the unit-information prior recommended by Eicher et al.^{26} and, as registered, the dilution model prior proposed by George^{28}, which reduces the influence of collinearity among covariates. The other premium estimates have no reported age of the rated (the last row of the age block of Table 2). Under measurement of success, other outcomes are the reference. Rated: men and Rated: women mark estimates for men or women only, and estimates for mixed samples are the reference. The stepwise regression implements the registered frequentist meta-regression check, with a 5% threshold for retaining variables and standard errors clustered at the study level. BMA treats the estimates as independent, so its inclusion probabilities can overstate the support for characteristics that vary only between studies. Covariate definitions are provided in Supplementary Table S23, diagnostics in Supplementary Table S24 and Supplementary Fig. S3, and other priors and samples in Supplementary Table S25 and Supplementary Figs S4 and S5.

TABLE 4. Implied beauty premiums after bias correction and full adjustment
| Part 1. Bayesian model averaging, overall | Mean (%) | 95% interval |
| --- | --- | --- |
| Full sample | 1.62 | −0.63, 3.86 |
| Full sample (stepwise) | 1.46 | −0.78, 3.71 |
| Part 2. Bayesian model averaging, subgroups | Mean (%) | 95% interval |
| Athletes | 0.34 | −11.76, 12.43 |
| Politicians | 4.63 | 0.12, 9.14 |
| Sex workers | 9.53 | 5.83, 13.23 |
| Students | −0.13 | −3.53, 3.27 |
| Teachers & scientists | 2.45 | −2.07, 6.98 |
| Rated: men | 2.58 | 0.11, 5.05 |
| Rated: women | 1.16 | −1.49, 3.81 |
| Earnings | 1.81 | −0.53, 4.15 |
| Low interpersonal intensity | 1.67 | −1.30, 4.64 |
| Mid interpersonal intensity | 1.63 | −0.47, 3.74 |
| High interpersonal intensity | 1.58 | −0.95, 4.11 |
| Low output measurability | 1.62 | −2.19, 5.42 |
| Mid output measurability | 1.62 | −1.03, 4.26 |
| High output measurability | 1.62 | −0.47, 3.70 |
| Part 3. Robust Bayesian meta-analysis, overall | Mean | 95% interval |
| Full sample (3lvl), model-averaged, BF_{10} = 0.62 | 0.65 | 0.00, 2.69 |
| Full sample (3lvl), given a premium | 1.70 | 0.41, 2.99 |
| Any cognitive control (3lvl), model-averaged, default priors, BF_{10} = 9.0 | 1.91 | 0.00, 3.35 |
| Any cognitive control (3lvl), given a premium | 2.16 | 0.95, 3.39 |
| Full sample (3lvl, data source), given a premium | 1.06 | −0.37, 2.49 |
| Excluding sex workers (3lvl), given a premium | 1.79 | 0.44, 3.07 |
| Standardized effect (3lvl, SD units), given a premium | 0.040 | 0.019, 0.060 |
| Partial correlations (3lvl), given an association | 0.047 | 0.029, 0.063 |
| Part 4. Occupations and the occupation-weighted estimate | Mean (%) | 95% interval |
| Frequentist three-level model, occupations (with the control) |  |  |
| Accountants and auditors | −0.91 | −6.01, 4.19 |
| Athletes | 0.76 | −9.27, 10.78 |
| Entrepreneurs | 3.33 | −14.21, 20.88 |
| Executives and managers | 3.12 | −0.40, 6.65 |
| Financial analysts | −4.73 | −16.77, 7.31 |
| General population | 2.47 | 0.45, 4.49 |
| Live streamers | 6.96 | −24.07, 37.99 |
| Other occupations | −1.22 | −5.48, 3.05 |
| Politicians | 3.27 | −0.22, 6.77 |
| Salespeople | 1.97 | −2.43, 6.37 |
| Scientists | 5.80 | −5.24, 16.83 |
| Students | −0.02 | −1.80, 1.75 |
| Teachers | 1.28 | −2.72, 5.28 |
| Sex workers | 10.60 | 5.42, 15.79 |
| Occupation-weighted estimates |  |  |
| Occupation-weighted estimate | 1.73 | −0.98, 4.44 |
| Without the control | 3.36 | 0.86, 5.87 |
| RoBMA (3lvl), default priors, given a premium (95% CrI) | 1.82 | 0.42, 3.26 |
Notes: Implied premiums in percent per standard deviation (SD) of beauty, standardized effects in SDs of the outcome, corrected for publication bias, for estimates with an objective cognitive control or from a quasi-experimental design, outside sex work (except the sex-worker rows). Parts 1 and 2 are fitted values of the model averaging of Table 3 at the profile given in the Methods, with 95% intervals centered on that fitted value, using its standard error in a regression on the stepwise-selected variables, clustered by study (Methods). In Part 2 the rows for interpersonal intensity and output measurability are nearly equal because the model averaging gives them little weight. Part 3 comes from three-level (3lvl) robust Bayesian meta-analysis (RoBMA): the two model-averaged rows also give the Bayes factor for a premium, and the others the mean given a premium, all with 95% credible intervals. Under our priors the averaged model for any cognitive control does not converge (Supplementary Table S28). The occupation rows of Part 4 are predictions of a frequentist three-level PET (precision-effect test) model at a standard error of zero for estimates with the control, with 95% confidence intervals clustered by study (Methods). Each adds one control term, common to all occupations, to the mean of its occupation, and six occupations have no estimate with the control (Supplementary Table S21). The sex-worker row comes from the same model without occupation indicators and adds the sex-work term to its prediction with the control. The occupation-weighted estimate gives occupations with a US employment figure (May 2025; politicians, May 2023)^{68,69}, together 19% of employment, their own means and other employment the unweighted mean of the 13 occupation means. It keeps PET (p = 0.20) and is not part of the registered protocol (Methods). The last row applies these weights to the RoBMA occupation model, with a 95% credible interval. Supplementary Tables S18, S21, S25, S29 and S33 give the RoBMA subgroup means with the control, the occupation means, other profiles, the subgroup definitions and the simple RoBMA.

## References

1. Hamermesh, D. S. Beauty Pays: Why Attractive People Are More Successful (Princeton University Press, 2011).

2. Nault, K. A., Pitesa, M. & Thau, S. The attractiveness advantage at work: a cross-disciplinary integrative review. Academy of Management Annals 14, 1103–1139 (2020).

3. Stinebrickner, R., Stinebrickner, T. & Sullivan, P. Beauty, job tasks, and wages: a new conclusion about employer taste-based discrimination. Review of Economics and Statistics 101, 602–615 (2019).

4. Ioannidis, J. P. A., Stanley, T. D. & Doucouliagos, H. The power of bias in economics research. Economic Journal 127, F236–F265 (2017).

5. Bartoš, F. et al. Footprint of publication selection bias on meta-analyses in medicine, environmental sciences, psychology, and economics. Research Synthesis Methods 15, 500–511 (2024).

6. Blanco-Perez, C. & Brodeur, A. Publication bias and editorial statement on negative findings. Economic Journal 130, 1226–1247 (2020).

7. Brown, A. L., Imai, T., Vieider, F. M. & Camerer, C. F. Meta-analysis of empirical estimates of loss aversion. Journal of Economic Literature 62, 485–516 (2024).

8. Card, D., Kluve, J. & Weber, A. What works? A meta analysis of recent active labor market program evaluations. Journal of the European Economic Association 16, 894–931 (2018).

9. DellaVigna, S. & Linos, E. RCTs to scale: comprehensive evidence from two nudge units. Econometrica 90, 81–116 (2022).

10. Elliott, G., Kudrin, N. & Wüthrich, K. Detecting p-hacking. Econometrica 90, 887–906 (2022).

11. Imai, T., Rutter, T. A. & Camerer, C. F. Meta-analysis of present-bias estimation using convex time budgets. Economic Journal 131, 1788–1814 (2021).

12. Neisser, C. The elasticity of taxable income: a meta-regression analysis. Economic Journal 131, 3365–3391 (2021).

13. Stanley, T. D., Doucouliagos, H., Ioannidis, J. P. A. & Carter, E. C. Detecting publication selection bias through excess statistical significance. Research Synthesis Methods 12, 776–795 (2021).

14. Vivalt, E. Specification searching and significance inflation across time, methods and disciplines. Oxford Bulletin of Economics and Statistics 81, 797–816 (2019).

15. Xue, X., Reed, W. R. & Menclova, A. Social capital and health: a meta-analysis. Journal of Health Economics 72, 102317 (2020).

16. Maier, M., Bartoš, F. & Wagenmakers, E.-J. Robust Bayesian meta-analysis: addressing publication bias with model-averaging. Psychological Methods 28, 107–122 (2023).

17. Bartoš, F., Maier, M., Wagenmakers, E.-J., Doucouliagos, H. & Stanley, T. D. Robust Bayesian meta-analysis: model-averaging across complementary publication bias adjustment methods. Research Synthesis Methods 14, 99–116 (2023).

18. Bartoš, F., Maier, M., Stanley, T. D. & Wagenmakers, E.-J. Robust Bayesian meta-regression: model-averaged moderation analysis in the presence of publication bias. Psychological Methods (2025). https: //doi.org/10.1037/met0000737. Advance online publication.

19. Bartoš, F., Maier, M. & Wagenmakers, E.-J. Robust Bayesian multilevel meta-analysis: adjusting for publication bias in the presence of dependent effect sizes. Behavior Research Methods 58, 165 (2026).

20. Keane, M. & Neal, T. Instrument strength in IV estimation and inference: a guide to theory and practice. Journal of Econometrics 235, 1625–1653 (2023).

21. Irsova, Z., Bom, P. R. D., Havranek, T. & Rachinger, H. Spurious precision in meta-analysis of observational research. Nature Communications 16, 8454 (2025).

22. Mathur, M. B. P-hacking in meta-analyses: a formalization and new meta-analytic methods. Research Synthesis Methods 15, 483–499 (2024).

23. Hamermesh, D. S. & Abrevaya, J. Beauty is the promise of happiness? European Economic Review 64, 351–368 (2013).

24. Fernandez, C., Ley, E. & Steel, M. F. J. Benchmark priors for Bayesian model averaging. Journal of Econometrics 100, 381–427 (2001).

25. Ley, E. & Steel, M. F. J. On the effect of prior assumptions in Bayesian model averaging with applications to growth regression. Journal of Applied Econometrics 24, 651–674 (2009).

26. Eicher, T. S., Papageorgiou, C. & Raftery, A. E. Default priors and predictive performance in Bayesian model averaging, with application to growth determinants. Journal of Applied Econometrics 26, 30–55 (2011).

27. Steel, M. F. J. Model averaging and its use in economics. Journal of Economic Literature 58, 644–719 (2020).

28. George, E. I. Dilution priors: compensating for model space redundancy. In IMS Collections Borrowing Strength: Theory Powering Applications – A Festschrift for Lawrence D. Brown, vol. 6, 158–165 (Institute of Mathematical Statistics, 2010).

29. Harper, B. Beauty, stature and the labour market: a British cohort study. Oxford Bulletin of Economics and Statistics 62, 771–800 (2000).

30. Scholz, J. K. & Sicinski, K. Facial attractiveness and lifetime earnings: evidence from a cohort study. Review of Economics and Statistics 97, 14–28 (2015).

31. Hamermesh, D. S., Gordon, R. A. & Crosnoe, R. “O Youth and Beauty:” children’s looks and children’s cognitive development. Journal of Economic Behavior & Organization 212, 275–289 (2023).

32. Gu, T. & Ji, Y. Beauty premium in China’s labor market: is discrimination the main reason? China Economic Review 57, 101335 (2019).

33. Hamermesh, D. S. & Biddle, J. E. Beauty and the labor market. American Economic Review 84, 1174–1194 (1994).

34. Mobius, M. M. & Rosenblat, T. S. Why beauty matters. American Economic Review 96, 222–235 (2006).

35. Thorndike, E. L. A constant error in psychological ratings. Journal of Applied Psychology 4, 25–29 (1920).

36. Eagly, A. H., Ashmore, R. D., Makhijani, M. G. & Longo, L. C. What is beautiful is good, but...: a meta-analytic review of research on the physical attractiveness stereotype. Psychological Bulletin 110, 109–128 (1991).

37. Langlois, J. H. et al. Maxims or myths of beauty? A meta-analytic and theoretical review. Psychological Bulletin 126, 390–423 (2000).

38. Zebrowitz, L. A. Reading Faces: Window to the Soul? (Westview Press, Boulder, CO, 1997).

39. Zebrowitz, L. A., Hall, J. A., Murphy, N. A. & Rhodes, G. Looking smart and looking good: facial cues to intelligence and their origins. Personality and Social Psychology Bulletin 28, 238–249 (2002).

40. Bourdieu, P. The forms of capital. In Richardson, J. G. (ed.) Handbook of Theory and Research for the Sociology of Education, 241–258 (Greenwood, New York, 1986).

41. Hakim, C. Erotic capital. European Sociological Review 26, 499–518 (2010).

42. Hakim, C. Beauty, intelligence and height: the black holes of sociology. Sociologica 7, 36–40 (2013).

43. Buss, D. M. Sex differences in human mate preferences: evolutionary hypotheses tested in 37 cultures. Behavioral and Brain Sciences 12, 1–14 (1989).

44. Kanazawa, S. & Kovar, J. L. Why beautiful people are more intelligent. Intelligence 32, 227–243 (2004).

45. Kanazawa, S. Intelligence and physical attractiveness. Intelligence 39, 7–14 (2011).

46. Mathews, C. A. & Reus, V. I. Assortative mating in the affective disorders: a systematic review and meta-analysis. Comprehensive Psychiatry 42, 257–262 (2001).

47. Plomin, R. & von Stumm, S. The new genetics of intelligence. Nature Reviews Genetics 19, 148–159 (2018).

48. Mitchem, D. G. et al. No relationship between intelligence and facial attractiveness in a large, genetically informative sample. Evolution and Human Behavior 36, 240–247 (2015).

49. Deryugina, T. & Shurchkov, O. Does beauty matter in undergraduate education? Economic Inquiry 53, 940–961 (2015).

50. Romi, T. Beauty effect on economy: a truth hidden in our subconscious. SSRN Working Paper 5032346 (2024). https://doi.org/10.2139/ssrn.5032346.

51. Brodeur, A., Carrell, S., Figlio, D. & Lusher, L. Unpacking p-hacking and publication bias. American Economic Review 113, 2974–3002 (2023).

52. Duval, S. & Tweedie, R. Trim and fill: a simple funnel-plot–based method of testing and adjusting for publication bias in meta-analysis. Biometrics 56, 455–463 (2000).

53. Stanley, T. D. & Doucouliagos, H. Picture this: a simple graph that reveals much ado about research. Journal of Economic Surveys 24, 170–191 (2010).

54. Andrews, I. & Kasy, M. Identification of and correction for publication bias. American Economic Review 109, 2766–2794 (2019).

55. Stanley, T. D. & Doucouliagos, H. Meta-regression approximations to reduce publication selection bias. Research Synthesis Methods 5, 60–78 (2014).

56. Havranek, T., Irsova, Z., Laslopova, L. & Zeynalova, O. Publication and attenuation biases in measuring skill substitution. Review of Economics and Statistics 106, 1187–1200 (2024).

57. Irsova, Z., Havranek, T., Bortnikova, K., Bartoš, F. & Luskova, M. Meta-analysis of field studies on beauty and professional success. Preregistration, OSF Registries (2026). https://doi.org/10.17605/OSF.IO/B3D7W.

58. Page, M. J. et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. BMJ 372, n71 (2021).

59. Rethlefsen, M. L. et al. PRISMA-S: an extension to the PRISMA statement for reporting literature searches in systematic reviews. Systematic Reviews 10, 39 (2021).

60. Havranek, T. et al. Reporting guidelines for meta-analysis in economics. Journal of Economic Surveys 34, 469–475 (2020).

61. Boetje, J. & van de Schoot, R. The SAFE procedure: a practical stopping heuristic for active learning-based screening in systematic reviews and meta-analyses. Systematic Reviews 13, 81 (2024).

62. Mulder, J. & van Aert, R. C. M. Bayes factor hypothesis testing in meta-analyses: practical advantages and methodological considerations. Research Synthesis Methods 17, 589–623 (2026).

63. Card, D. & Krueger, A. B. Time-series minimum-wage studies: a meta-analysis. American Economic Review 85, 238–243 (1995).

64. Egger, M., Davey Smith, G., Schneider, M. & Minder, C. Bias in meta-analysis detected by a simple, graphical test. BMJ 315, 629–634 (1997).

65. Stanley, T. D. Meta-regression methods for detecting and estimating empirical effects in the presence of publication selection. Oxford Bulletin of Economics and Statistics 70, 103–127 (2008).

66. Bartoš, F. & Schimmack, U. Z-curve plot: a visual diagnostic for publication bias in meta-analysis. Preprint arXiv:2509.07171, arXiv (2025). https://doi.org/10.48550/arXiv.2509.07171.

67. Feldkircher, M. & Zeugner, S. Benchmark priors revisited: on adaptive shrinkage and the supermodel effect in Bayesian model averaging. IMF Working Paper 09/202, International Monetary Fund, Washington, DC (2009). https://doi.org/10.5089/9781451873498.001.

68. U.S. Bureau of Labor Statistics. May 2025 national occupational employment and wage estimates, United States. Occupational Employment and Wage Statistics (2026). https://data.bls.gov/oes/#/area/ 0000000/2025.

69. U.S. Bureau of Labor Statistics. May 2023 national occupational employment and wage estimates, United States. Occupational Employment and Wage Statistics (2024). https://www.bls.gov/oes/2023/may/oes_ nat.htm.

70. Irsova, Z., Havranek, T., Bortnikova, K., Bartoš, F. & Luskova, M. Meta-analysis of field studies on beauty and professional success. OSF (2026). https://doi.org/10.17605/OSF.IO/UVTYX.
