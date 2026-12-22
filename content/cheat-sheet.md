> One page to read on the morning of the exam, also as [a PDF to print](../AZ-900-Quick-Reference.pdf).

## Service types, by what you manage
- **IaaS:** you manage the OS and everything above it. Example: Virtual Machines.
- **PaaS:** a managed platform you build your app on. Example: App Service, Azure SQL Database.
- **SaaS:** finished software, the least to manage. Example: Microsoft 365.
- **Serverless:** the provider runs and scales the servers, and you pay for what runs. Example: Azure Functions.

## Deployment models
- **Public** is shared and offered to anyone, **private** serves one organization, **hybrid** combines the two.

## Cost
- **CapEx** is paid upfront for assets, **OpEx** is ongoing and follows use. The cloud is OpEx.
- Estimate with the **Pricing Calculator**, follow and budget in **Cost Management**, organize with **tags**.
- Pay as you go has no commitment, reservations and savings plans give a discount for 1 or 3 years, spot is cheap and can be interrupted, Azure Hybrid Benefit reuses your licenses.

## Hierarchy and regions
- **Management group, then subscription, then resource group, then resource**, all through **Azure Resource Manager**.
- A **region** groups datacenters, an **availability zone** protects within a region, a **region pair** protects across two regions.

## Compute, what to use when
- **VM** for full control, **App Service** for web apps, **Container Instances** for one container, **AKS** for many, **Functions** for event-driven code, **Virtual Desktop** for desktops.
- **A VM needs** a size, an OS disk, a network interface, a VNet and subnet, and a network security group. Data disks and a public IP are optional.

## Networking
- **VNet** and **subnet** are your private network, **peering** joins two VNets.
- **VPN Gateway** is encrypted over the internet, **ExpressRoute** is a private line that does not use it.
- A **public endpoint** is on the internet, a **private endpoint** is a private IP for the service inside your VNet.

## Storage
- **Blob** for unstructured data, **Files** for shares, **Queue** for messages, **Table** for NoSQL, **Disk** for VM disks.
- Tiers: **Hot, Cool, Cold, Archive**. Storage gets cheaper and access gets dearer.
- Redundancy: **LRS, ZRS, GRS, GZRS**. Resilience and cost both rise.
- The usual account is **general-purpose v2**. **Standard** is on hard disks, **Premium** on solid-state disks for low latency. **Data Box** moves very large amounts offline.

## Identity and security
- **Microsoft Entra ID** (was Azure AD) is cloud identity. **Authentication** is who you are, **authorization** is what you can do.
- **MFA** adds a second proof, **SSO** is one sign-in for many apps, **Conditional Access** sets rules for sign-in, **passwordless** is more secure than a password, **Entra Domain Services** gives managed domain join and group policy.
- **RBAC** grants least privilege with a role at a scope, and access is inherited below it.
- **Zero Trust** always verifies, **defense in depth** layers protection, **Defender for Cloud** watches your posture.

## Governance
- **Azure Policy** enforces rules and reports compliance. **Resource locks** stop change (ReadOnly) or deletion (CanNotDelete).
- **Purview** governs data, **Service Trust Portal** holds compliance documents.

## Management and monitoring
- **Portal, Cloud Shell, CLI, PowerShell** to manage, **Arc** for what is outside Azure, **ARM templates and Bicep** for infrastructure as code.
- **Advisor** recommends, **Service Health** shows the status of Azure, **Azure Monitor** collects data (Log Analytics, Alerts, Application Insights).

## About the exam
- Three domains: cloud concepts (25 to 30%), architecture and services (35 to 40%), management and governance (30 to 35%).
- The pass mark is **700 out of 1000**, in **45 minutes**, usually with **40 to 60 questions**, with no hands-on labs and no prerequisites.
