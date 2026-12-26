# Capstone Project Choice Sheet 2: AI Software Engineering Investigation and Repair Agent

## Project Overview

An AI-powered software engineering agent designed to help development teams investigate, diagnose, and resolve software errors.

The agent will connect to an engineering team's codebase and deployment platform, such as GitHub and Vercel, to monitor deployment failures, retrieve error logs, investigate the underlying causes, and implement potential fixes.

Rather than simply suggesting solutions based on error messages, the agent will investigate the codebase, examine relevant files and dependencies, identify possible causes, and determine what additional information it needs to resolve an issue.

Once a potential fix has been implemented and tested, the agent will create a pull request containing the proposed changes and an explanation of the issue and its resolution.

The engineering team can review and approve the changes before merging them into the main codebase.

The goal is to reduce the time developers spend investigating and resolving software errors while improving the efficiency of the software development lifecycle.

---

## 1. Steps: Can we write them in advance?

The general process involves the following steps:

1. Connect to the team's GitHub repository and deployment platform.
2. Retrieve deployment information, build errors, and runtime logs.
3. Analyse the error and identify relevant information.
4. Investigate the codebase to identify potentially affected files and dependencies.
5. Examine related commits, code changes, and other relevant information.
6. Determine whether additional investigation is necessary.
7. Identify the likely cause of the error.
8. Implement a potential fix in a separate working branch.
9. Run relevant tests and evaluate the proposed changes.
10. If the tests fail, investigate the failure and determine the next course of action.
11. Generate an explanation of the identified problem and proposed solution.
12. Create a pull request for the engineering team to review.

Although the general process has a defined structure, the agent must determine how to investigate each issue based on the information it receives.

For example:

- If an error points to a particular file, the agent can investigate that file and its dependencies.
- If the cause is unclear, it can examine related files, commits, and deployment logs.
- If a proposed fix fails testing, it can investigate the test failure and reconsider its approach.
- If the available information is insufficient, it can request additional context rather than attempting an unreliable fix.

## 2. Value: Is the task worth several times the cost of chat?

Software developers spend considerable time investigating errors, reviewing deployment logs, tracing bugs through codebases, identifying root causes, implementing fixes, and testing their changes.

This becomes particularly time-consuming when errors are difficult to reproduce or involve multiple parts of an application.

The proposed system aims to reduce the time spent on these activities by automating parts of the debugging and repair process.

Its value comes from:

- Reducing the time required to investigate software errors.
- Automating repetitive debugging activities.
- Identifying potential causes of deployment failures.
- Implementing and testing proposed fixes.
- Reducing the workload associated with routine software maintenance.
- Allowing developers to focus on more complex engineering tasks.

The system is intended to function as an engineering assistant capable of investigating and resolving issues, rather than simply providing code suggestions.

## 3. Checkable Outcome: Can we check the results without asking the model?

The agent's findings and proposed fixes can be independently verified using existing software engineering tools.

Examples include:

- Comparing identified errors against actual deployment and runtime logs.
- Checking proposed code changes against the original codebase.
- Running automated tests to verify whether the proposed fix works.
- Running linting and type-checking tools to identify additional issues.
- Checking whether the application builds successfully.
- Deploying changes to a preview environment to verify application behaviour.
- Reviewing the pull request and its associated changes.

The system will also provide an explanation of its investigation, the files modified, the changes made, and the tests performed.

This allows developers to independently review the agent's work before accepting its proposed solution.

## 4. Risky Actions: What steps change real data or spend money, and which require human approval?

The agent will interact with external development and deployment platforms.

Potential actions include:

| Action                                      | Human approval                    |
| ------------------------------------------- | --------------------------------- |
| Retrieve deployment information             | No, after authorised access       |
| Read error and runtime logs                 | No, after authorised access       |
| Read repository files and commit history    | No, after authorised access       |
| Analyse errors and investigate the codebase | No                                |
| Create a working branch                     | No, within authorised permissions |
| Modify code in the working branch           | No, within authorised permissions |
| Run automated tests                         | No                                |
| Create a pull request                       | No, within authorised permissions |
| Merge changes into the main branch          | Yes                               |
| Trigger production deployment               | Yes                               |
| Modify production configuration             | Yes                               |

For the initial implementation, the agent will have restricted repository permissions and will work in a separate branch.

It will be able to implement proposed fixes and create pull requests, but merging changes into the main branch and deploying to production will require human approval.

The system will also maintain a record of its investigation, tool usage, and code modifications.

## 5. Real Data: Is there real data we are allowed to use?

The project will use real software repositories, deployment information, and error logs obtained through authorised integrations.

Potential data sources include:

**GitHub API**

- Source code and repository files.
- Commit history.
- Branches.
- Issues.
- Pull requests.
- Repository activity.

**Vercel API and Logs**

- Deployment information.
- Build logs.
- Runtime logs.
- Deployment events.
- Build failures and application errors.

**Testing and Validation Tools**

- Automated test results.
- Build results.
- Linting results.
- Type-checking results.
- Preview deployment results.

Possible approaches to obtaining data include:

1. Connecting to personal or authorised GitHub repositories containing real applications.
2. Using public open-source repositories to investigate existing code and development activity.
3. Connecting to an authorised Vercel test project to retrieve deployment and runtime information.
4. Introducing controlled errors into test applications to evaluate the agent's ability to investigate and resolve them.

The initial implementation will use an authorised GitHub repository and a Vercel test deployment.

## 6. Size: Can one person finish an MVP within the program timeframe?

The initial version will focus on investigating and resolving a limited category of software errors using one repository and one deployment platform.

### Proposed MVP Features

1. **GitHub integration:** Connect to a GitHub repository and retrieve source code, commit history, branches, and related information.

2. **Vercel integration:** Connect to a Vercel project and retrieve deployment information, build logs, and available runtime logs.

3. **Error investigation:** Analyse retrieved errors and determine which parts of the codebase may be responsible.

4. **Codebase exploration:** Examine relevant files, dependencies, and related code to investigate potential causes.

5. **Agentic decision-making:** Determine what additional information or tools are required to investigate an issue.

6. **Fix implementation:** Implement a proposed solution in a separate working branch.

7. **Testing and validation:** Run relevant tests, builds, linting, and type checks to evaluate the proposed fix.

8. **Pull request creation:** Create a pull request containing the proposed changes, an explanation of the identified issue, and test results.

9. **Human approval:** Allow developers to review and approve proposed changes before merging.

### Proposed System Flow

Vercel Deployment and Runtime Logs
→ Error Detection and Retrieval
→ AI Software Engineering Agent
→ Codebase Investigation
→ Root Cause Identification
→ Fix Implementation
→ Automated Testing and Validation
→ Pull Request Creation
→ Engineering Team Review and Approval

### MVP Scope

- Integrate GitHub and Vercel.
- Focus initially on a limited category of application and deployment errors.
- Use one LLM provider.
- Implement a limited set of code investigation and modification tools.
- Restrict code modifications to a separate working branch.
- Use automated tests and build processes to validate proposed fixes.
- Require human approval before merging changes or deploying to production.

---

## Expected Demonstration

Given access to a software repository and its associated Vercel deployment, the agent should be able to retrieve an error, investigate the codebase, identify its likely cause, implement a proposed fix, run relevant tests, and submit the changes through a pull request for the engineering team to review.
