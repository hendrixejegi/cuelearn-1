# Capstone Project Choice Sheet 1: AI Project Progress Reporting Agent

## Project Overview

An AI-powered reporting agent designed to help project managers and large teams reduce the time spent collecting project updates, tracking progress, and preparing reports for stakeholders.

The agent will gather project information from connected project management platforms, analyse team activities, identify completed tasks, outstanding work, blockers, and potential delays, and generate progress reports for relevant stakeholders.

It will also be able to investigate missing or conflicting information by retrieving additional records or requesting updates from relevant team members.

The goal is to reduce the administrative workload associated with project reporting and improve visibility into project progress.

## 1. Steps: Can we write them in advance?

The basic reporting process involves the following steps:

1. Connect to project management platforms.
2. Retrieve project updates, task information, and team activities.
3. Analyse the collected information.
4. Identify completed tasks, outstanding work, overdue tasks, and potential blockers.
5. Identify missing or conflicting information that requires further investigation.
6. Retrieve additional information or request clarification where necessary.
7. Generate a project progress report.
8. Send the report to the relevant stakeholders after approval.

Although the reporting process has a general structure, the agent may need to determine what additional information to retrieve, which records to investigate, and which team members to contact based on the information it discovers.

## 2. Value: Is the task worth several times the cost of chat?

Project managers and large teams spend considerable time:

- Following up with team members for progress updates.
- Checking different project management platforms.
- Reviewing completed and outstanding tasks.
- Identifying project blockers and potential delays.
- Compiling information from different sources.
- Writing and distributing reports to stakeholders.

The proposed system aims to automate much of this work, reducing the time spent on administrative reporting.

Its value comes from reducing reporting overhead, improving project visibility, and allowing project managers to spend more time on project execution and decision-making.

## 3. Checkable Outcome: Can we check the results without asking the model?

The agent's reports and findings can be checked against the original project records.

Examples include:

- Comparing reported task statuses against actual task records.
- Verifying completion percentages against project data.
- Checking reported deadlines against established project milestones.
- Confirming reported blockers against team updates and task comments.
- Verifying that reports are delivered to their intended recipients.

The system will maintain references to the records used to generate its reports, allowing project managers to verify the information independently.

## 4. Risky Actions: What steps change real data or spend money, and which require human approval?

The agent will interact with external project management and communication platforms.

Potential actions include:

| Action | Human approval |
|---|---|
| Retrieve project information | No, after authorised access |
| Analyse project progress | No |
| Investigate missing information | No, within authorised access |
| Generate progress reports | No |
| Request updates from team members | Yes |
| Send reports to stakeholders | Yes |
| Modify task statuses or deadlines | Yes |
| Escalate project issues to management | Yes |

For the initial implementation, the agent will primarily have read-only access to project information.

Actions that communicate externally or modify project records will require human approval before execution.

## 5. Real Data: Is there real data we are allowed to use?

The system can retrieve project information from authorised project management platforms and publicly accessible development projects.

Potential data sources include:

- **Jira API:** Project tasks, statuses, assignees, deadlines, comments, and activity history.
- **GitHub API:** Issues, pull requests, commits, milestones, and project activity.
- **Trello API:** Boards, cards, task statuses, due dates, and activity.
- **Asana API:** Project tasks, assignments, milestones, and progress updates.

For the initial implementation, possible data sources include:

1. Public GitHub projects and their development activity.
2. An authorised test workspace containing realistic project information.
3. Synthetic project data representing team activities, missing updates, conflicting information, and project delays.

## 6. Size: Can one person finish an MVP within the program timeframe?

The initial version will focus on one project management platform and a limited set of agent capabilities.

### Proposed MVP Features

1. **Project data integration:** Connect to one project management platform and retrieve project information.
2. **Project analysis:** Analyse task statuses, deadlines, milestones, and team updates.
3. **Issue identification:** Identify missing updates, overdue tasks, conflicting information, and potential blockers.
4. **Information investigation:** Determine what additional information is required and retrieve relevant records.
5. **Follow-up:** Request clarification or missing updates from relevant team members.
6. **Report generation:** Generate structured progress reports containing completed tasks, outstanding work, blockers, and potential risks.
7. **Human approval:** Allow project managers to review and approve reports before distribution.
8. **Report distribution:** Send approved reports to designated stakeholders.

### Proposed System Flow

Project Management Platform
→ Data Retrieval
→ AI Project Reporting Agent
→ Information Investigation
→ Report Generation
→ Human Approval
→ Report Distribution

### MVP Scope

- Integrate one project management platform initially.
- Use one LLM provider.
- Implement a limited number of investigation tools.
- Use authorised project data.
- Require human approval before external communication.
- Avoid automatic modification of project records.