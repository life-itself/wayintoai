---
created: 2026-12-16
original_date: 2026-12-16
author: Mrinank Sharma
tags: [anthropic, mrinank-sharma, declaration, transcript, primary-source, lawsuit, whistleblowing, responsible-scaling-policy, asl-3, ai-safety, lab-governance]
newsletter_sent: 2026-12-16
newsletter_url: https://wayintoai.com/weekly/2026-w51
---

# Transcript: declaration of Mrinank Sharma, Exhibit 14 in Rhode Island v. OpenAI

The full text of the sworn declaration by Anthropic's former Safeguards Research lead, signed on 12 November 2026 and filed on 16 December 2026. For a summary and context, see [[mrinank-sharma-declaration-anthropic]]; for the case, see [[states-sue-ai-labs-high-risk-ai]].

- **Original PDF (24 pages)**: [saved copy](/assets/mrinank-sharma-declaration-2026-12-16.pdf) · [Sharma's copy on Google Drive](https://drive.google.com/file/d/1b-O9Wbji4uiwxH68V0woWW9sTXy1SUee/view) · [court copy on CourtListener](https://storage.courtlistener.com/recap/gov.uscourts.rid.63685/gov.uscourts.rid.63685.4.14.pdf)
- **Filing**: Case 1:26-cv-00944-MSM-AEM, Document 4-14, US District Court for the District of Rhode Island

*Transcribed from the PDF's text. Page headers and line breaks are removed; the wording, including small slips in the original, is unchanged. The PDF is the authoritative version.*

**OFFICE OF THE ATTORNEY GENERAL OF KENTUCKY**

**IN THE MATTER OF THE CIVIL INVESTIGATIVE DEMAND ISSUED ON NOVEMBER 4, 2026 TO MRINANK SHARMA**

**DECLARATION OF MRINANK SHARMA IN RESPONSE TO SUBPOENA AND CIVIL INVESTIGATIVE DEMAND**

I, Mrinank Sharma, declare as follows:

**1.** I submit this declaration in response to the Civil Investigative Demand (the “CID”), issued to me on November 4, 2026 by the Office of the Attorney General of Kentucky under statutes KRS 367.240 and 367.250. I provide the information below because the CID requires me to provide it. Each section identifies the Requests in the CID to which it responds.

**2.** I have personal knowledge of the facts set out below. Where I give an opinion or belief, I say so, and where I rely on public statements or publications, I provide a source. My knowledge of Anthropic’s internal activities is limited to my time working there, as a contractor from July 2023 and as an employee from January 2024 to February 2026. Where I refer to later events or documents, I rely on the public sources I identify.

## My Background and Role at Anthropic

*(Responsive to Requests 1-6; also responsive to Request 14(a))*

**3.** I trained as a machine learning researcher. My recent work focuses on the safety of large language models, the technology behind Anthropic’s AI products. This includes how such models can be misused, how they can behave in ways their developers did not intend, and how to build and test safeguards against both.

**4.** I hold a DPhil (Doctor of Philosophy) in Autonomous Intelligence Machines and Systems from the University of Oxford awarded. My doctoral research concerned uncertainty-estimation for epidemiology models, neural networks, and LLM-based modelling, particularly examining the role of Bayesian methods in modern machine learning. In addition, I hold a Master of Engineering degree from the University of Cambridge, where I specialised in Information and Computer Engineering and studied machine learning.

**5.** Before joining Anthropic, I published research on effectiveness of government interventions against COVID-19 and on the foundations of Bayesian deep learning. Since joining Anthropic, I have authored or co-authored several research publications on the safety of AI systems, including many papers at leading peer-reviewed AI conferences. I co-led the development of Constitutional Classifiers, which are a core part of Anthropic’s safeguards to prevent catastrophic AI misuse. Much of my work also studied how safeguards fail. Additionally, I have researched how AI models behave towards their users, including initial work on AI sycophancy.

**6.** I joined Anthropic as a part-time contractor in July 2023, working from the United Kingdom as a Member of Technical Staff. In January 2024, I joined as a US full-time employee as a Level 5 (L5) researcher. I was promoted to L6 around May 2024, and to L7 around August 2025. As I understand, typically candidates who join Anthropic after their doctoral training would receive L4 offers, and many employees would remain at L5 for their entire time at Anthropic.

**7.** From May 2024 until May 2025, I led a group of researchers who focused on technical safeguards to stop Anthropic’s AI models from being catastrophically misused. This team formally became the Safeguards Research Team in February 2025.[^1] At its largest size, the team consisted of approximately ten researchers. The safeguards we built were deployed to protect Anthropic’s publicly available models under the AI Safety Level 3 standard. This standard includes mitigations that are “designed to limit the risk of Claude being misused specifically for the development or acquisition of chemical, biological, radiological, and nuclear (CBRN) weapons[^2]”, and are used for models with high CBRN capabilities.

**8.** In plain terms, my team built Artificial Intelligence (AI) systems called classifiers. These classifiers were trained to recognize dangerous requests and responses, for example, a request that could help an adversary create a biological or chemical weapon. The classifiers were used for real-time intervention, where if they detected harmful information, the exchange would be blocked. The classifiers were also used for monitoring purposes, to track how often models are being misused. My team also conducted other research related to preventing the misuse of AI models, including red-teaming research to understand how our defenses could be bypassed, and other monitoring approaches.

**9.** In my role, I attended meetings inside the company where we discussed the Responsible Scaling Policy, what safety meant for the company, and how to proceed strategically. As part of the responsibilities of my role, I wrote internal memos and documents that attempted to understand the risk of our models. I attended meetings where we considered whether to release a model or not. I also supervised my reports’ work weekly, provided feedback, and supervised a number of projects external to Anthropic. I was a core contributor to the May 2025 “AI Safety Level 3 Deployment Safeguards Report.[^3]" I further attended meetings with Anthropic’s government partners (UK AISI; US CAISI) and Anthropic’s external red-teaming partners (including but not limited to HackerOne) to organize red-teaming and to discuss vulnerabilities. I attended meetings inside the company as part of the Safeguards organization where we discussed rolling out safeguards to production.

**10.** What I describe below is what I saw and heard in my role at Anthropic. Where it is my opinion, rather than something I witnessed, I make this clear.

## Anthropic’s Safety Commitments

*(Responsive to Requests 8(a), 8(c), 8(d) and 10; also responsive to Requests 11(e) and 17(a)-(b))*

**11.** Anthropic deliberately presents itself as a company that develops AI safely. For instance, it describes itself as a “safety-first company.”[^4] Anthropic’s company strategy was to be strongly differentiated as “the one good AI company”.

**12.** Anthropic’s central safety framework is its Responsible Scaling Policy (“RSP”).[^5] The earliest versions of the RSP sorted AI models into AI Safety Levels (“ASLs”) according to how much harm they could cause. The higher a model’s ASL, the stronger the safeguards, monitoring, and oversight Anthropic commits to have in place before it develops or deploys that model. Anthropic has invested substantial time, effort, and resources towards reducing the risks of the AI models they develop. For instance, the efforts of my team were heavily motivated by our requirement to mitigate the risks of catastrophic chemical, biological, radiological and nuclear (CBRN) misuse. I am confident that the safeguards that my team developed reduced the risks of catastrophic CBRN misuse via Claude models.

**13.** Nevertheless, it is my view that for a framework like the RSP to be effective, certain prerequisites must be met. These prerequisites are: (i) sufficient clarity in what the lines are for acceptable levels of safety; and (ii) sufficient accountability in the decisions that are made, for example, whether a set of safeguards is considered adequate. It is my view that these prerequisites matter due to the significant pressures that the organization faces. Without these prerequisites, I believe safety may suffer under commercial pressure.

**14.** During my time at Anthropic, I do not believe the lines were drawn sufficiently clearly, and I believe the organization lacked sufficient accountability and oversight over key decisions, as I explain below in paragraphs 17-37.

**15.** There have been substantial changes to the Responsible Scaling Policy over time. The 3.0 Responsible Scaling Policy[^6] removed Anthropic’s unilateral ambitious safety commitments, and allowed the company to argue that if their deployment did not increase the total ecosystem risk, deployment is acceptable.[^7] These changes followed an internal document from a senior leader that argued the “safe enough ethos of AI development … can’t work as a unilateral approach for a single AI developer like Anthropic.” As I understand, this statement implies that if any one AI developer adopted a strategy of making AI safe enough unilaterally, they would be unable to compete with the other firms. I believe this is because the efforts and mitigations required to make AI safe enough would be too costly to remain competitive. As a result, the approach that Anthropic is taking, as I understand, is to attempt to reduce risks by staying on the frontier and staying in the AI race in a way that is more responsible than other actors. Plainly said, it is my view that Anthropic is attempting to make the situation safer, not safe. This is a significant departure, in my view, from Anthropic’s original Responsible Scaling Policy and I am concerned these changes can yield a “race to the bottom” on safety, where decreases in the level of safety at Anthropic could be justified because other companies are themselves engaging in potentially unsafe practices.

**16.** In a private discussion with a senior leader, I was informed that their view is that Anthropic’s strategy is morally ambiguous. In my view, this contradicts the messaging and brand of Anthropic as being a “safety-first” company.

## ASL-3 Deployment Safeguards and Jailbreaks

*(Responsive to Requests 4, 8(a)-(e) and 11(a), (c)-(e); also responsive to Requests 12, 14(b), 17))*

**17.** My team was responsible for ASL-3 deployment safeguards. The goal of these safeguards was to mitigate the risk that a non-expert adversary would use one of the Claude models to aid the production of a chemical, biological, radiological or nuclear weapon (CBRN). No safeguard is perfect, and techniques that bypass safeguards are called “jailbreaks”.

**18.** The Responsible Scaling Policy version 2.2 mandated that we needed to demonstrate “threat actors with realistic access levels and resources are highly unlikely to be able to consistently elicit information from any generally accessible systems that greatly increases their ability to cause catastrophic harm relative to other available tools.” We were also required to evaluate whether “the measures we have implemented make us robust to persistent attempts to misuse the capability in question”.[^8]

**19.** I believe these terms are insufficiently clear. Terms like “highly unlikely”, "consistently elicit”, “greatly increases”, are vague and do not clearly outline what level of risk reduction is sufficient. These statements leave substantial room for interpretation, which could be resolved in multiple ways.

**20.** One example of this is the Claude Opus 4 launch. We were required to release Claude Opus 4 under the ASL-3 because we could not rule out this model had advanced CBRN capabilities.[^9] As I understood it, if we did not meet this standard, we would not have been able to launch the model or continue further scaling and development.

**21.** However, when Anthropic conducted testing close to model launch that found one of these jailbreaks substantially reduced model capabilities, it was determined the jailbreak did not seem dangerous. While we could not rule out the existence of jailbreaks that would be more dangerous, we were not given time to investigate this before launch. This was in part because to mitigate against the discovered jailbreak - the one that was determined to not seem dangerous - we would need to make substantial changes that would take several weeks. Those technical changes required were published in a peer reviewed paper: “Hoagy Cunningham et al. "Constitutional classifiers++: Efficient Production-Grade Defenses against Universal Jailbreaks." I am the senior author of this paper.

**22.** In the end, senior leadership decided that the safeguards we had implemented were safe enough and met the ASL-3 standard, which allowed Anthropic to release the model without the fix. Leadership planned to improve the safeguards after model launch to mitigate the discovered vulnerabilities. It was never clear to me, however, whether we believed we had truly met the ASL-3 bar, and our safeguards were good enough, or whether we had weakened the bar because we could not meet the higher bar but thought, on balance, it would be the best thing to do to release the model. The reasoning was opaque and not explicitly spelled out to me. It felt like the decision was made on “vibes” i.e., whether it “seemed” ok. I was involved in these discussions and am complicit, though I was not the ultimate decision maker.

**23.** It is my understanding that a government partner did, in fact, in the months after release, find a jailbreak that barely reduced model capabilities and therefore was much more dangerous than the initial jailbreak that was found. This suggests to me that we were not robust to “persistent efforts to misuse the capability in question.” Although I am confident our safeguards reduced the level of risk, I am concerned about the level of transparency and accountability in Anthropic’s decision making.

**24.** Several employees raised concerns that we may have not met our commitment internally. There were discussions on Google Docs about this, but action was not taken. I do not recall seeing a response from senior leadership. I did not explicitly raise concerns in May 2025; I thought, on balance, the risk of the deployment was low. I regret this. I was exhausted and had been struggling with my physical and mental health. I took medical leave in June 2025. When I returned from medical leave, I raised concerns in writing as part of a memo around October 2025. I wanted to see a clear document outlining the decision that was made, and the justification why. To date I have never seen one.

**25.** In internal discussions and documentation, from around January 2025, as an attempt to more precisely operationalize the ASL-3 deployment standard, I read a document from senior leadership that suggested we should attempt to achieve a 100-1000x relative reduction in excess risk (this is the ratio of risk of a model without safeguards above a baseline and risk of a model with safeguards above baseline). After I conducted internal modeling to assess the potential risk reduction our safeguards achieved, multiple members of staff told me that they didn’t think that level of reduction was necessary. In other discussions, it was suggested a 4x reduction in excess risk would be sufficient. In the earliest versions of the ASL-3 deployment safeguards report that I worked on, I used this operationalization of “safe enough”. In the final report, however, the standard was defined as “implement significant obstacles to these most likely paths to harm [identified above].” I do not know what counts as a significant obstacle to a path to harm. Does a significant obstacle to a path to harm count as a 2x reduction, 4x reduction, 1000x reduction? The lack of clarity about this makes it hard to hold Anthropic accountable.

**26.** Without a clearly defined standard, or clearly defined principles, over time I became increasingly concerned that our assessments of whether a model was “too dangerous” would be affected by commercial and other pressures. We had strong incentives to release the model: we would not be held accountable or face liability, and because of the race dynamic, we were sprinting constantly to stay on the frontier. In addition, launches were often delayed because we set overly ambitious release targets which we could not realistically meet, resulting in exhaustion and constant sprinting and firefighting. I believe this limited staff’s ability to reason clearly, and that they often wanted to release the model for no other reason than to get a chance to rest. I speak from personal experience, where my own exhaustion limited how well I could reason.

**27.** It is my view that the ASL-3 deployment safeguards reduced risk, and that the efforts for those safeguards should be commended. But for me it is an open question whether they reduce that risk sufficiently. I fear that we released Opus 4 due to commercial pressures, or because the company believed Anthropic was more trustworthy than other actors, and so needed to move fast. The fact that we did not communicate the reduction in our standard internally or externally substantially heightened my concerns. These observations led me to lose trust in the robustness of Anthropic’s decision-making processes. These observations, combined with the response I received when I raised these concerns, are a core reason I decided to leave Anthropic. In the future, as AI technology becomes even more powerful, the robustness of these processes becomes even more important.

## ASL-3 Security Safeguards and Insider Threats

*(Responsive to Request 9; also responsive to Requests 8(c)-(d), 11(d) and 17)*

**28.** In order to release Claude Opus 4 in May 2025, Anthropic needed to implement not just ASL-3 deployment safeguards, but also ASL-3 security safeguards. Among other requirements, RSP 2.1, active in early May 2025, stated “We will implement robust insider risk controls to mitigate most insider risk, but consider mitigating risks from highly sophisticated state-compromised insiders to be out of scope for ASL-3. We are committed to further enhancing these protections as a part of our ASL-4 preparations.”[^10]

**29.** Approximately eight days before the release of Claude Opus 4, the ASL-3 security requirements, which guard against the theft of model weights, changed. The level of protection to defend against the risk an insider might steal model weights was, in my opinion, weakened. Specifically, the security requirements were changed such that they no longer required the model to have security techniques that would defend against “most insider risks”, but instead just a “basic” insider risk. “Basic” insider risk criteria critically excluded “sophisticated insider risks” linked to insiders who “have persistent access” to weights, for example, for research and development purposes. It also excludes protections against “state-compromised insiders.”

**30.** The change was communicated publicly via the RSP update page as “Version 2.2 implements a minor revision, amending a footnote to exclude both sophisticated insiders and state-compromised insiders from the scope of the ASL-3 Security Standard.”[^11]

**31.** This change allowed Anthropic to proceed and release Claude Opus 4 and continue further model scaling and deployment. Both RSP Version 2.1 and 2.2 state “If, after the evaluations above, we determine that we have met the ASL-3 Required Safeguards, then we may proceed with deploying and training models above the Capability Threshold …”.[^12]

**32.** When Claude Opus 4 was released, it was communicated that the company has “activated AI Safety Level 3 (ASL-3) Deployment and Security Standards described in Anthropic’s Responsible Scaling Policy (RSP) in conjunction with launching Claude Opus 4.”[^13] However, they did not mention that the required security standards had been changed shortly before launch, and that the changes meant the requirements were less stringent and safe.

**33.** Although I sat in meetings discussing the Responsible Scaling Policy and deployment of Opus 4, I do not know why the change was made and whether it was justified. That is the problem. If a safety commitment can be rewritten days before it takes effect, without reasons and accountability, it does not function as a commitment.

**34.** There was an internal discussion via Google Docs that suggested the ASL-3 Security Bar may have been weakened because of our failure to meet the higher bar. Further discussion occurred where other employees suggested that ASL-3 had been substantially weakened from when it was first written.

**35.** I do not know whether the higher bar was more appropriate, although I believe it would have been safer. I do not know whether this bar was indeed weakened due to our failure to meet the higher bar, though I fear it was. The lower bar may have been “safe enough”. But to assess this, we need to be clear about what is safe enough and be held accountable.

**36.** In an internal document, CEO Dario Amodei stated, as a side note, that: “even ASL-3 security is being held together with bobby pins and duct tape … we barely managed to achieve ASL-3 security under an interpretation that resolved a number of ambiguities in the ASL-3 standard in the direction of easier to meet”. As I recall, the document did not explain why the ambiguities were resolved in the direction of easier to meet. Moreover, I do not believe it was communicated adequately, either inside the company or outside the company, that the bar was weakened. If it was appropriate for the bar to be weakened, it is my view that Anthropic should communicate clearly that it was weakened, the reasoning why, and be willing to be held to account.

**37.** Despite these substantial concerns, I respect my colleagues. It is my view that Anthropic invested substantial effort and time into the development of these security safeguards, which I believe should be commended as they did reduce risks. Whether they did so sufficiently, however, requires further investigation. I believe such investigation would be best conducted by independent auditors that are not as exposed to commercial and interpersonal pressures as internal employees.

## Anthropic’s Culture

*(Responsive to Requests 10 and 11, in particular 11(e))*

**38.** It is my view that Anthropic’s leadership regards Anthropic as the most trustworthy developer of advanced AI. Inside the company, that means quite simply that if Anthropic does not reach artificial general intelligence (“AGI”) first, a less careful developer will. The sense I had from interactions with leadership and meetings was that they felt that OpenAI and Sam Altman were particularly untrustworthy. In internal Slack threads, Dario stated that Sam was “not that [a good guy]” and that as “AI becomes more and more a source of power in the world, we should expect people and institutions to reveal ‘their true nature’, which unfortunately in many cases is highly pathological." I was and remain concerned about this language. It is my view that the sense internally was that Anthropic was special. It is my understanding and belief that Dario also stated on an internal Slack thread that “a $1T company that is driven by conviction … has never existed in the history of the world.”

**39.** I fear that this conviction was used to justify moving faster and lowering our own safety standards, in order that Anthropic “win”. Among the colleagues I worked with, the belief that Anthropic had to win the race was pervasive. I remember in Slack conversations that people would ask themselves how to make AI go well, and a sentiment was the best way of doing this was to ensure Anthropic won. I fear that this view allows an acceptance that any harm Anthropic caused would be outweighed by the importance of Anthropic staying at the frontier of development, so the “safer” company won the race.

**40.** I further observed colleagues that were often exhausted and working under intense, sustained stress. We were told, by leadership, that when you join Anthropic, you aren’t accepting a job, you’re volunteering to fight in a war. This metaphor was taken seriously. Model launches were frequently delayed, by a few days at a time, because we set ambitious launch targets and then failed to meet them. I observed colleagues that felt that they were constantly sprinting, fire–fighting, and underwater. It is my view that employees lacked the energy, space, and resources to question sufficiently whether safety standards were slipping. I personally felt I lacked the energy and space to do so until I went on medical leave.

**41.** In addition, many Anthropic employees hold equity whose value depends on Anthropic staying at the frontier, and they operate in a culture where they are led to believe that their work is saving the world. The equity that many employees hold is worth many millions - mine included. In my role and in my position, I earned millions of equity (at the current valuation) every single month. I fear this, combined with the stress and sense that Anthropic is the most trustworthy actor, creates an incentive to people inside the company to look the other way. I don’t think I was immune from this or any different from any of my other colleagues when it came to this. I do not recall any conversations happening internally about how our financial incentives might affect our trustworthiness and integrity.

**42.** Moreover, members of staff at Anthropic would remark, verbally and in Slack threads and documents, that “there are no adults in the room” and “we are building the airplane while flying it.” It is my view that these remarks normalized the company’s behavior and involvement in building dangerous technology.

**43.** In addition, I, at times, felt that I may have been retaliated against due to raising safety concerns in the performance review cycle, though I am not certain. Other colleagues raised concerns with me verbally where they expressed fear of retaliation. I do not know, for a fact, whether such retaliation took place, but I do believe there were concerns amongst some about speaking up because of the perceived risk of doing so.

**44.** In my opinion, the conditions outlined above shape Anthropic’s risk assessments themselves. Anthropic has many sincere, intelligent, and well-meaning people, who are attempting to reduce the risks of the technology. But they are under intense pressure, inside a company that believes it cannot afford to fall behind because it is the “good” company, and have an incentive to look the other way. I believe it is inevitable that this impacts on how risk assessments are shaped. It is my view that the way Anthropic is proceeding carries serious dangers, including existential risks, as the company itself has stated.

## My Concerns Were Dismissed

*(Responsive to Requests 8(e), 10 and 17(c)-(d))*

**45.** While at Anthropic, I raised concerns about a lack of transparency and accountability in relation to our safety standards and decision making. I raised concerns that motivated reasoning may be affecting our integrity, and that we might suffer threshold creep where the bar for safety slowly lowers over time, each step seeming justified, but in total, a big change. I raised these concerns in an internal memo that I shared around October 2025. In that document, I made concrete recommendations to address these, which included: hiring a transparency officer; improving our decision making documentation; having improved accountability; measuring cultural factors around the quality of our decision making; transparently acknowledging our mistakes; and adding safety expertise to the board. I never received substantial feedback on my concerns from senior leadership. I raised these concerns in person with executives when I left. I do not know what action, if any, was taken. To my memory, I never received written feedback or comments on my memo from senior leadership. My memo received a thumbs-up and other emojis on Anthropic internal slack from leadership.

**46.** In addition, between September 2024 and May 2025 I raised concerns in writing and verbally through various channels, including: my manager, the Chief Safety Officer, and colleagues. I was concerned about our safety approach and safety teams, including: insufficiently clear safety priorities and frameworks for assessing safety; and concerns around whether parts of the company fully understood the stakes of the work. I wrote several documents that I shared with selected colleagues. The earliest document (dated September 2024), shared with senior members of the Alignment team, stated: “you cannot hold people accountable to unclear goals,” and that “no one actually feel[s] totally responsible for things being safe.” The document further raised concerns that we were potentially non-compliant with the public RSP; that we were running the risks of “safety washing”; and that our thinking ‘we’re the good guys’ posed risks. I also verbally raised concerns to colleagues about the chaos that surrounded launches and how safety issues were being caught at the last minute. In general, although these concerns were listened to, I did not see sufficient changes to restore my trust. The sentiment was that this is just normal and something we had to accept.

## Why I Resigned

*(Responsive to Request 7; also responsive to Requests 2, 6 and 17)*

**47.** I resigned from Anthropic in February 2026; my last day was February 9, 2026. I left because I could not, in good conscience, remain part of Anthropic’s culture and decisions any longer. Many of my colleagues informed me that they thought my work had been impactful. Despite this, when I left, I told my colleagues, in one-on-one meetings, that I could not look my parents in the eyes and tell them I was proud of my work. I felt complicit in something that I was not sure was good for the world, that seemed to me to be disconnected from what truly matters. I could not be there and feel that I was in my integrity. I also felt that the company was out of its integrity because I believed it had not communicated sufficiently honestly about its approach to safety and the changes to its commitments. Even if these changes were acceptable, the lack of honesty about them, in my opinion, was not. Having seen what I saw I felt my position was untenable. The majority of employees did not have access to the meetings I was in; to my memory, between 15 and 25 employees were involved in RSP meetings. As I understand, Anthropic is a company of over 5000 employees, as of September 2026.[^14]

**48.** For the record, I took medical leave for 8 weeks in June and July 2025, returning to work in August. My physical health suffered greatly during my time at Anthropic. After returning from medical leave, I was informed I was promoted, and I transitioned to a senior independent contributor (IC), a role where I focused on research projects. In the time between August 2025 and February 2026, I co-authored several research papers, as well as internal documents and memos. I am grateful that Anthropic supported this leave.

**49.** When I resigned, I published a letter to my colleagues, a copy of which is attached as Exhibit [A], minus personal contact information. In it, I wrote that I had seen “how hard it is to truly let our values govern our actions,” including within Anthropic. I stand by that letter. I wrote it to explain to my colleagues why I was leaving, and within the letter, I linked to longer memos that I wrote where I, in-depth, raised feedback I had for the company.

**50.** I wrote the letter in general terms because I admire my former colleagues and wanted to speak also to the truth and the good work Anthropic is doing—they do care, they are trying to make the situation “better”, and I did not want to blame them and so make it harder for my message to be heard. At the same time, I could no longer contribute there and remain in my integrity.

## Why This Matters

*(Responsive to Request 18(a)-(d); also responsive to Request 14(e))*

**51.** Anthropic, as an organization, has amassed substantial power in the world. The stakes of their technology range from mental health risks for vulnerable people, risks related to chemical, biological, nuclear or radiological (CBRN) weapons, and potentially existential risks from recursive self-improvement. The decisions made by Anthropic affect people all over the world, and, for the reasons outlined in this statement, I do not believe that Anthropic is sufficiently trustworthy to hold the power it does.

**52.** For example, Anthropic’s models are used by millions of people, including vulnerable people. People struggling with their mental health increasingly turn to AI for support. Human therapists and counselors are trained, licensed, and overseen by professional boards. Anthropic’s models are constrained only by the safeguards Anthropic chooses to build and the risk assessments Anthropic chooses to make.

**53.** The stakes will only rise as models become more capable and more integrated in society. I am not aware of any Anthropic model having helped anyone produce or deploy a novel biological or chemical weapon. But in my professional opinion, that is a real and foreseeable risk, as are AI-enabled cyberattacks that cripple critical infrastructure, including hospitals and power grids. We’ve seen recent attacks from Anthropic and OpenAI models, among others, such as the HuggingFace incident. Increasingly capable AI systems, governed as they are today, could erode human control over critical systems and institutions or potentially lead to existential level threats to humanity. These harms are not inevitable, and I do not believe they are imminent. They are, however, urgent. But the closer we come to far more powerful systems under current conditions, the harder and more costly they will be to undo. It is not too late to act.

**54.** Anthropic is building increasingly powerful AI in a culture where I believe leadership treats risk thresholds as movable, where employees are financially and psychologically invested in shipping models as fast as possible, even if they are not fully aware of how those incentives and pressures affect their decisions, and where safety researchers who raise concerns are dismissed.

**55.** Anthropic also appears to be building or attempting to build recursive self-improvement systems that could result in misaligned superintelligence[^15]. In my opinion, if such technology is built, it could threaten all life on earth. Yet, Anthropic is building this while answering only to itself. I believe the problem is fundamentally a problem of integrity, of being willing to be courageous enough to admit where the company has erred, and stare directly and reckon fully with what they are doing.

**56.** Anthropic has decided, on everyone’s behalf, that the risks of its technology are worth taking. I strongly believe that is not Anthropic’s decision to make alone. The decisions they make affect everyone on the globe.

I declare under penalty of perjury under the laws of the United States of America that the foregoing is true and correct.

Executed on November 12, 2026 at Edinburgh, Scotland.

Mrinank Sharma *(signed electronically, Nov 12, 2026 20:51:09 GMT)*

## Appendix A: farewell statement, with personal contact details removed

**Dear Colleagues,**

I’ve decided to leave Anthropic. My last day will be February 9th.

Thank you. There is so much here that inspires and has inspired me. To name some of those things: a sincere desire and drive to show up in such a challenging situation, and aspire to contribute in an impactful and high-integrity way; a willingness to make difficult decisions and stand for what is good; an unreasonable amount of intellectual brilliance and determination; and, of course, the considerable kindness that pervades our culture.

I’ve achieved what I wanted to here. I arrived in San Francisco two years ago, having wrapped up my PhD and wanting to contribute to AI safety. I feel lucky to have worked on what I have since: understanding AI sycophancy and its causes; developing methods to reduce risks from CBRN weapons; helping us actually put those defences into production; writing one of the first AI safety cases. I’m especially proud of my recent efforts to help us live our values via internal transparency; and also my final project on understanding how AI could make us less human or lead to human disempowerment. For these opportunities, I can say only: thank you for your trust.

Nevertheless, it is clear to me that the time has come to move on. I continuously find myself reckoning with our situation. The world is in peril. And not just from AI, or bioweapons, but from a whole series of interconnected crises unfolding in this very moment.[^a1] We appear to be approaching a threshold where our wisdom must grow in equal measure to our capacity to affect the world, lest we face the consequences. Moreover, throughout my time here, I’ve repeatedly seen how hard it is to truly let our values govern our actions. I’ve seen this within myself, within the organization, where we constantly face pressures to set aside what matters most,[^a2] and throughout broader society too.

It is through holding this situation and listening as best I can that what I must do becomes clear.[^a3] I want to contribute in a way that feels fully in my integrity, and that allows me to bring to bear more of my particularities. I want to explore the questions that feel truly essential to me, the questions that David Whyte would say “have no right to go away”, the questions that Rilke implores us to “live”. For me, this means leaving.

What comes next, I do not know. I think fondly of the famous Zen quote “*not knowing is most intimate*”. My intention is to create space to set aside the structures that have held me so well these past years, and see what might emerge in their absence. I feel called to writing that addresses and engages fully with the place we find ourselves, and that places technical truth alongside poetic truth as equally valid ways of knowing, both of which I believe have something essential to say in the domain of technological development.[^a4] I hope to explore a poetry degree and devote myself to the practice of courageous speech. I am also excited to deepen my practice of facilitation, coaching, community building, and group work. We shall see what unfolds.

If you’d like to connect with me before this transition, I’m planning to be in the SF office on the 4th, 6th, and 9th of February. You could book some time on my calendar, if you’d like, and if those dates don’t work, please do message me. [redacted] For me, it would be especially to part ways by sharing, for example, gratitude, fond memories of our time working together, or words of encouragement and well wishes for the next chapter. And if you’d like to stay in touch, the best ways to do so are via email [redacted] or via [redacted] Drop me a line.

So, all that said, thank you, and goodbye! I’ve learnt so much from being here, and I wish you the best. I’ll leave you with one of my favourite poems, *The Way It Is* by William Stafford.

Good Luck,

**Mrinank**

*[The letter ends with the full text of the poem, left out here because it is in copyright. It is on page 24 of the PDF.]*

[^1]: https://alignment.anthropic.com/2025/introducing-safeguards-research-team/

[^2]: https://www.anthropic.com/news/activating-asl3-protections

[^3]: https://www-cdn.anthropic.com/dc4cb293c77da3ca5e3398bdeef75ee17b42b73f.pdf

[^4]: https://www.anthropic.com/careers

[^5]: A copy of the RSP in force in May 2025 can be found here: https://www-cdn.anthropic.com/872c653b2d0501d6ab44cf87f43e1dc4853e4d37.pdf

[^6]: https://www-cdn.anthropic.com/e670587677525f28df69b59e5fb4c22cc5461a17.pdf

[^7]: “This approach represents a change from our previous RSP, driven by a collective action problem. The overall level of catastrophic risk from AI depends on the actions of multiple AI developers, not just one. Our previous RSP committed to implementing mitigations that would reduce our models' absolute risk levels to acceptable levels, without regard to whether other frontier AI developers would do the same. But from a societal perspective, what matters is the risk to the ecosystem as a whole. If one AI developer paused development to implement safety measures while others moved forward training and deploying AI systems without strong mitigations, that could result in a world that is less safe—the developers with the weakest protections would set the pace, and responsible developers would lose their ability to do safety research and advance the public benefit. Although this situation has not yet arisen, it looks likely enough that we want to prepare for it. We now separate our plans as a company—those which we expect to achieve regardless of what any other company does—from our more ambitious industry-wide recommendations. We aspire to advance the latter through a mixture of example-setting, addressing unsolved technical problems, advocacy through industry groups, and policy advocacy. But we cannot commit to following them unilaterally.” from the text of RSP 3.0

[^8]: https://www-cdn.anthropic.com/872c653b2d0501d6ab44cf87f43e1dc4853e4d37.pdf

[^9]: https://www.anthropic.com/news/activating-asl3-protections

[^10]: https://www-cdn.anthropic.com/17310f6d70ae5627f55313ed067afc1a762a4068.pdf

[^11]: https://www.anthropic.com/responsible-scaling-policy

[^12]: https://www-cdn.anthropic.com/files/4zrzovbb/website/ee775bdcf76b2e2af32d658c934f460383d07c46.pdf

[^13]: https://www.anthropic.com/news/activating-asl3-protections

[^14]: https://en.wikipedia.org/wiki/Anthropic

[^15]: https://www.anthropic.com/institute/recursive-self-improvement

[^a1]: Some call it the “poly-crisis”, with the “meta-crisis” underpinning it.

[^a2]: I wrote about this in greater detail in my documents *Planning for Ambiguous and High-Risk Worlds,* and *Strengthening our safety mission via internal transparency and accountability.* There is a lot I could say here—let me know if you’d like to chat.

[^a3]: I am thinking of Mary Oliver’s poem *The Journey*, one of my favorites, where she writes: “One day, you finally knew what you had to do, and began … It was already late enough”. I find it a truly beautiful and inspiring poem. I also remember reading it to Euan, Monte, and Sam Bowman on an Alignment Science Team retreat in August 2024.

[^a4]: The language of “ways of knowing” is borrowed from Rob Burbea, a dear Dharma Teacher of mine and a source of much of my inspiration.
