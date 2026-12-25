# AWS Serverless SaaS — proposed pilot

[Español](COMMERCIAL-BRIEF.es.md) · [See the demonstration](README.md) · [Compare the AWS demonstrations](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.md)

For those who will build software used by several companies and want to settle the design before coding.

## What the pilot helps you decide

**How is each company's data separated, and what must be built first?**

1. We choose one type of data and one background task.
2. We define who can create, view, change and delete that data.
3. We walk through the task: what happens if it fails, repeats or belongs to another company.
4. We order the construction work in stages.

## What you receive

| Deliverable | It is complete when |
| --- | --- |
| Permission table | It includes the cases that must be rejected between companies |
| List of decisions | Each one has an owner or a date to settle it |
| Construction plan | Each stage states how its completion will be checked |

These are proposed deliverables. Final scope, price and dates are agreed in writing before work starts.

## What I need from you

- A description of the product and who will use it.
- The data it will store, without real examples.
- How many companies you expect and their usage.

Do not send passwords, access keys or customer data. You keep control of your accounts and authorize every change.

## What is tested and what is not

The design rules and the repeated-task example pass 11 tests in GitHub Actions on Linux and Windows. **It is a design: the application and its infrastructure are not built.** Isolation between companies is described but not proven. [Validation record](VALIDATION.md)

## What is not included

Coding the application, the Terraform code and deployment to AWS. They are a separate project.

The pilot does not guarantee savings or compliance with a standard, and it does not include ongoing support or a service-level agreement (SLA). Charges from AWS and other providers belong to the account owner. Commercial use of the code requires a separate agreement.

## Next step

[Contact Emanuel González Michea](https://www.linkedin.com/in/emanuel-gonzalez-michea/) and include who will use the system, what data it will store and how many companies you expect.
