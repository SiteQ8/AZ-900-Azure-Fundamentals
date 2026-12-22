> The first of three domains, and the smallest. It gives you the vocabulary for everything else, so start here.

## What is cloud computing

Cloud computing is delivering computing services (servers, storage, databases, networking, software, and more) over the internet, and paying only for what you use. Instead of buying and running your own datacenter, you rent capacity from a provider like Microsoft Azure and consume it on demand.

## The shared responsibility model

Security and operations are split between you and the cloud provider, and the split changes with the service type. A simple rule: **you are always responsible for your data, your accounts and identities, and your devices.** The provider is always responsible for the physical datacenter, the physical network, and the physical hosts.

| Responsibility | On-premises | IaaS | PaaS | SaaS |
|---|---|---|---|---|
| Data, identities, accounts | You | You | You | You |
| Applications | You | You | Shared | Provider |
| Operating system | You | You | Provider | Provider |
| Physical hosts, network, datacenter | You | Provider | Provider | Provider |

The further you move toward SaaS, the more the provider handles and the less you do.

## Cloud service types

- **IaaS (Infrastructure as a Service):** you rent the raw infrastructure (virtual machines, storage, networks) and manage the OS and everything above it. Most control, most responsibility. Example: an Azure Virtual Machine.
- **PaaS (Platform as a Service):** you get a managed platform to build and run apps without managing the OS or servers. Example: Azure App Service, Azure SQL Database.
- **SaaS (Software as a Service):** you use finished software over the internet and manage almost nothing. Example: Microsoft 365.

To remember: **IaaS = you manage most, SaaS = you manage least, PaaS = in between.**

## Serverless

In a serverless service you bring your code or a container, and the provider runs the servers, adds more when the load grows, and takes them away when it falls. You usually pay only for what runs, so an idle app costs little or nothing. The servers still exist, but they are not yours to size, patch, or watch. **Azure Functions**, **Azure Logic Apps**, and **Azure Container Apps** work this way.

## Cloud deployment models

- **Public cloud:** services run on the provider's shared infrastructure and are offered to anyone. No CapEx and easy to scale, but you do not control the hardware.
- **Private cloud:** cloud infrastructure used by a single organization, in its own datacenter or hosted for it. More control and can meet strict requirements, but you carry the cost and maintenance.
- **Hybrid cloud:** combines public and private so workloads can move between them. Sensitive systems stay private, and you use the public cloud when you need more capacity.
- You will also hear **multi-cloud** (using more than one provider) and **Azure Arc** (manage resources across on-premises, multi-cloud, and edge from Azure).

## The consumption-based model, CapEx and OpEx

- **Capital expenditure (CapEx):** a large upfront purchase of physical assets, like buying servers. On-premises systems are mostly CapEx.
- **Operational expenditure (OpEx):** paying for a service as you use it, as an ongoing cost. The cloud is OpEx.
- The **consumption-based model** means you pay only for the resources you use, scale up or down as needed, and stop paying when you stop using. You do not pay for idle capacity, and the cost is easier to plan.

## Benefits of the cloud

- **High availability:** services stay running with minimal downtime, backed by service level agreements.
- **Scalability:** add capacity to meet demand, either **vertically** (scale up, a bigger machine) or **horizontally** (scale out, more machines).
- **Elasticity:** scale automatically up and down as load changes, so you pay for what you actually need.
- **Reliability:** the system keeps working and recovers from failures, helped by a distributed, global design.
- **Predictability:** predictable performance (through scaling) and predictable cost (through the consumption model and cost tools).
- **Security:** a shared responsibility, with a large set of built-in security tools and global compliance certifications.
- **Governance:** enforce standards and stay compliant at scale with policies and templates.
- **Manageability:** manage resources through the portal, command line, or code, and let the platform manage infrastructure for you.

## Which cloud model for which case

- **Public cloud** suits startups, variable or unpredictable demand, and anyone who does not want to buy hardware and needs to grow quickly at low cost.
- **Private cloud** suits strict regulatory or data residency needs, or legacy systems that require full control of the environment.
- **Hybrid cloud** suits those who keep sensitive data on-premises and grow in the public cloud, and those who migrate step by step.

## Which service type for which case

- **IaaS** when you need to lift and shift an existing server, want full control of the operating system, or run test and development environments.
- **PaaS** when you want to build and ship applications quickly and focus on your code instead of servers.
- **SaaS** when you need finished software such as email or collaboration tools, with no maintenance.

## Cloud pricing models

- **Pay as you go:** pay for exactly what you use with no commitment, best for variable or short-lived workloads.
- **Reservations:** commit to one or three years for a large discount on steady, predictable workloads.
- **Savings plan for compute:** commit to an hourly amount for one or three years, for steady use that moves between compute services.
- **Spot pricing:** deep discounts on spare capacity for workloads that can tolerate interruption, such as batch jobs.
- **Azure Hybrid Benefit:** reuse existing Windows Server and SQL Server licenses to lower cost.

## Domain 1 in short

- Cloud computing is computing over the internet, on demand and paid for as you use it.
- Service types: IaaS, PaaS, SaaS, in decreasing order of what you manage.
- Serverless: the provider runs and scales the servers, and you pay for what runs.
- Deployment models: public, private, hybrid.
- CapEx is upfront and physical, OpEx is ongoing and follows what you consume.
- In the shared responsibility model, you always own your data, identities, and devices.
