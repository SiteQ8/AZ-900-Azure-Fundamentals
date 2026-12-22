> The last of three domains, at 30 to 35%. Many people study it too little, because its tools are specific to Azure and look like nothing they know from elsewhere. Give it as much time as the second domain.

## Managing cost

### What affects your cost
- **Resource type, size, and settings** (a bigger VM costs more).
- **Region** (prices differ between regions, and moving data between regions can add cost).
- **Ingress and egress:** data coming in is usually free, data going out is often charged.
- **Billing model:** pay as you go, reservations, or the Azure Hybrid Benefit (reuse existing licenses).

### Tools to estimate and control cost
- **Pricing Calculator:** estimate the cost of services before you deploy them. The TCO Calculator, which older books describe beside it, has been retired. **Azure Migrate** now compares the cost of your own servers with their cost in Azure, in what it calls a business case.
- **Microsoft Cost Management:** analyze actual spending, set **budgets**, and get alerts when you approach a limit.
- **Tags:** attach name and value labels to resources (for example, department or project) to organize and report cost.

Three choices lower the cost. A **reservation** commits to one resource for one or three years at a discount, a **savings plan** commits to an hourly amount on compute for the same time, and **spot** uses spare capacity cheaply for workloads that can be interrupted.

## Governance and compliance

- **Azure Policy:** enforce rules on resources, such as "only allow these regions" or "require a tag," and report on compliance across your estate.
- **Resource locks:** prevent accidental change or deletion. A **CanNotDelete** lock allows edits but blocks deletion, a **ReadOnly** lock blocks both. The portal calls them Delete and Read-only. Locks apply even to owners.
- **Microsoft Purview:** govern and understand your data across the organization, including classification and lineage.
- **Service Trust Portal:** Microsoft's hub for compliance reports, audit documents, and trust information.
- **Azure Blueprints**, which older books describe, retires on 31 January 2027. Deployment stacks and template specs take its place.

Policy and locks complete each other: a policy decides what resources may look like, and a lock protects what already exists.

## Managing and deploying resources

- **Azure portal:** the web based graphical console for managing everything.
- **Azure Cloud Shell:** a browser based shell with tools preinstalled, running either **Azure CLI** (cross platform commands) or **Azure PowerShell** (cmdlets).
- **Azure CLI and PowerShell:** command line ways to automate management from your own machine.
- **Azure Arc:** extend Azure management and governance to servers, Kubernetes, and services running on-premises, at the edge, or in other clouds.
- **ARM templates and Bicep:** infrastructure as code, declaring what you want in a file so deployments are repeatable and consistent.

Use the portal to learn and for one off tasks, and the command line and code for what repeats and grows.

## Monitoring

- **Azure Advisor:** personalized recommendations across cost, security, reliability, performance, and operational excellence.
- **Azure Service Health:** the status of Azure services that affect you, including outages and planned maintenance for your specific resources.
- **Azure Monitor:** the platform that collects metrics and logs from your resources. It includes:
  - **Log Analytics:** query and analyze collected log data.
  - **Azure Monitor Alerts:** notify or act when a condition is met.
  - **Application Insights:** monitor the performance and behavior of your applications.

In short: **Advisor** recommends improvements, **Service Health** tells you if Azure itself has a problem, **Azure Monitor** collects and analyzes your telemetry.

## What infrastructure as code gives you

Declaring your resources in an ARM template or a Bicep file makes deployments **repeatable**, so you get the same result every time, **consistent** across environments like test and production, and **reviewable and version controlled** like any other code. You describe the desired state, and Azure Resource Manager makes it real.

## Domain 3 in short

- Cost depends on type, size, region, and egress. Estimate with the Pricing Calculator, control with Cost Management, budgets, and tags.
- Azure Policy enforces rules and reports compliance, resource locks prevent change or deletion.
- Manage through the portal, Cloud Shell, CLI, PowerShell, Arc, and infrastructure as code.
- Advisor recommends, Service Health reports Azure status, Azure Monitor (Log Analytics, Alerts, Application Insights) collects and analyzes.
