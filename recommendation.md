# Results before the workflow fix

These are the case results before `run_workflow()` was updated to check all order IDs in a request.

| Design | Cases | Correct | Steps | Tokens |
| --- | ---: | ---: | ---: | ---: |
| Workflow | 25 | 21 | 71 | 5,000 |
| Agent | 25 | 25 | 81 | 10,540 |

# Results after the workflow fix

| Design | Cases | Correct | Steps | Tokens |
| --- | ---: | ---: | ---: | ---: |
| Workflow | 25 | 25 | 78 | 5,980 |
| Agent | 25 | 25 | 81 | 10,540 |

# Assignment response

## 1. Which design would I ship?

I would ship the workflow design for the current task. It handles the tested order requests correctly after adding a loop to look up each order ID, and it uses fewer tokens than the agent design.

## 2. Design considerations

### a. Can I write down the steps?

Yes. The tricky part was extending the existing workflow to handle requests that contain multiple order IDs. I added a loop to look up each order, then added a rule that collects the cancelled orders and drafts one combined reply. If none are cancelled, the workflow replies that none were cancelled.

### b. Is the task worth the cost?

No. For this task, running an agent costs more than the workflow. An agent may become useful if requests become less predictable or require decisions across several kinds of information. For example, a customer might ask to change the delivery address for one order and request a refund for another. The system would need to identify both orders, check their statuses, apply the right policy to each request, and explain any action it could not take.

### c. Can I check the results without the model?

Yes. The expected replies can be checked with code by matching required text, or a person can review whether each reply answers the request correctly.

## 3. Numbers behind my choice

The figures below come from a **scripted stand-in** for the workflow and agent. They are not measurements of a live model or production system. For the standard run across all 25 cases after the fix, the workflow used 5,980 tokens and the agent used 10,540. That makes the workflow about **43.3% cheaper** by token count.

| Request type | Workflow tokens | Agent tokens | Workflow reduction |
| --- | ---: | ---: | ---: |
| Standard run of all cases | 5,980 | 10,540 | 43.3% |
| Single-order cases | 3,200 | 5,920 | 45.9% |
| Opening-hours request | 1,000 | 1,850 | 45.9% |
| Multiple-task messages | 1,980 | 4,020 | 50.7% |

For single-order cases, both designs took the same number of steps. For the opening-hours request, they also took the same number of steps, while the workflow used fewer tokens. For messages with multiple tasks, the workflow took fewer steps and used less than half the agent's tokens.

## Summary

Ship the workflow design for the current order-support task. It passed all 25 cases after the fix and used 43.3% fewer tokens than the agent in the scripted stand-in run. Consider an agent if future requests require more flexible decisions across multiple tasks or policies.
