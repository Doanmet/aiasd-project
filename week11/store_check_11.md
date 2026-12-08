# Week 11 — Store pre-review

Store: Huawei App Gallery
Version tested: 1.0.1
Phone: Xiaomi 17T

## A. The checklist

| # | Item | Result | Note |
|---|---|---|---|
| 1 | Launch and completeness | ok | I installed the app from the test track. All main screens work. |
| 2 | Review account (Demo, console) | problem | I did not add a demo account to the console. |
| 3 | Account deletion | problem | There is no "Delete account" option in the app. |
| 4 | Privacy policy (store page and app) | problem | There is no link to the priivacy policy. |
| 5 | Data sent to AI (disclosure and permission) | problem | Chatbot questions go to Groq. The app does not tell the user that. |
| 6 | Reporting AI content | ok | The chatbot answer has a Report button. The app said the report was received when used. |
| 7 | Privacy forms | problem | I have not filled in the Data safety form yet. |
| 8 | Store page (and Turkey) | ok | The description and screenshots are there. The app name and content matches. |
| 9 | Permissions | ok | The app only asks for internet permission. |
| 10 | Technical condition | ok | The screens fit the phone fine. The chatbot answers does not take long time. App as a whole feels smooth to use |

## B. The critical reviewer

### B.1 What I asked

Act as a Huawei AppGallery reviewer who wants to reject WikiCampus.
Review the project proposal, requirements and privacy policy that I give.
Identify the three strongest potential reasons for rejection.

### B.2 The assistant's three reasons, word for word

### Critical Reviewer – Huawei AppGallery

As a Huawei AppGallery reviewer, I identified the following three potential reasons for rejecting WikiCampus:

**1. Missing Account Deletion Feature**

WikiCampus allows students to create accounts and log in using email verification codes. However, the project requirements do not mention an account deletion feature. Huawei AppGallery Review Guideline 7.3 requires apps with account systems to allow users to deregister their accounts. If users cannot delete their accounts from the app, this could be a reason for rejection.

**2. Insufficient User-Generated Content Moderation**

WikiCampus allows students to create posts, write replies, create study groups, and send group messages. Although the project includes a feature for reporting chatbot answers, there is no clear evidence of a reporting or moderation system for regular user-generated content. Huawei AppGallery Review Guidelines 4.13 and 4.14 require developers to manage user-generated content through appropriate filtering, reporting, and community management mechanisms. This creates a potential rejection risk.

**3. Insufficient Disclosure of Third-Party AI Data Sharing**

WikiCampus uses the Groq API to process chatbot questions. However, the provided project documents do not clearly explain whether users are informed about sending their questions to this third-party service or whether their consent is obtained. Huawei AppGallery Review Guidelines 7.2, 7.5, and 7.11 require transparent disclosure of personal data processing, third-party data sharing, and user consent. If this information is missing from the privacy policy or the application, Huawei may reject the app.

**Additional observation:**

The project requirements explicitly include a chatbot answer reporting feature (REQ-013). Therefore, it would be incorrect to claim that WikiCampus has no AI-content reporting mechanism at all. However, this feature does not automatically satisfy the broader moderation requirements for student posts, replies, and group chats.

### B.3 My checks


| Reason | The guideline page I read (link) | What I found |
|---|---|---|
| 1 | https://developer.huawei.com/consumer/en/doc/app/50104-07 (7. User Privacy) | Rule 7.3 says the privacy policy must show how users can ask to delete their data. If an app has accounts, users must be able to delete their account easily. The rule number is right. WikiCampus has no delete account button so this problem is real. |
| 2 | https://developer.huawei.com/consumer/en/doc/app/50104-04 (4. App Content) | Rule 4.13 is about terrorist groups. Rule 4.14 is about content that hurts religious, racial or other groups. Neither is about user posts. The right rule for user content is 4.18. It asks for content filtering, a report button, and contact info. WikiCampus has no report button for posts, replies, and group messages, so the problem is real, but the rule numbers are wrong. |
| 3 | https://developer.huawei.com/consumer/en/doc/app/50104-07 (7. User Privacy) | Rule 7.2 says the privacy policy must explain how, why, and where data is used, including third parties. Rule 7.5 says users must say yes before data is used, when needed. Both numbers are right. Rule 7.11 is about safe data use like HTTPS, not sharing data with third parties. The right rule for sharing is 7.12: the policy must say what data is shared. WikiCampus sends chatbot questions to Groq with no warning, so the problem is real, but 7.11 is the wrong number. |

Answered: 1 — I will add a "Delete account" button in Settings. The app will aks the user to confirm, and then the server deletes the account and email. I will test this in the new build.

Wrong: 2 — The assistant said rules 4.13 and 4.14 are about user content. I read them on the Huawei page. 4.13 is about terrorist groups, and 4.14 is about content that hurts religious or racial groups. The right rule for user content is 4.18. So the rule numbers in reason 2 are wrong. (Reason 3 also has a small mistake: 7.11 is about HTTPS, not sharing with third parties.)

## C. The host
| Part | Host | Plan | Ends on | Where I read it (link) | Checked on |
|---|---|---|---|---|---|
| Server | Railway | Trial | 2027-01-05, or earlier if the trial credit runs out | https://railway.com/project/0850a76d-41c7-4697-98bc-c2a2b9f2bc44/service/a243e1d7-3dc8-4ebf-94a5-d5971ac841bc?environmentId=f1180888-223c-4e92-b307-3eb4bea1c0a8  | 2026-12-08 |
| Database | SQLite on the Railway server; no separate database service | No separate plan; stored with the server | Same as the server trial | https://railway.com/project/0850a76d-41c7-4697-98bc-c2a2b9f2bc44/service/a243e1d7-3dc8-4ebf-94a5-d5971ac841bc?environmentId=f1180888-223c-4e92-b307-3eb4bea1c0a8  | 2026-12-08 |

Data after a restart: lost (I added data, then fully restarted and redeployed the server. The data was gone. SQLite is on the server with no persistent volume attached.)

## D. Decisions (by Saturday)

<!--
One row for every finding: from the checklist (A3), the critical reviewer (B2), or a classmate (issue #).
Decision: fixed / not fixed. If fixed: the version of the new build and the number of your issue. If not fixed: why.

Her bulgu için bir satır: kontrol listesinden (A3), eleştirel gözden geçirenden (B2) ya da bir sınıf arkadaşından (issue #).
Decision: fixed / not fixed. Düzelttiysen: yeni build'in sürümü ve issue'nun numarası. Düzeltmediysen: neden.
-->

| Finding | Source | Decision | New version / issue, or why not |
|---|---|---|---|
|  |  |  |  |
