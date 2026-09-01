## Which cloud service type gives you the most control over the operating system?
- [x] Infrastructure as a Service (IaaS)
- [ ] Platform as a Service (PaaS)
- [ ] Software as a Service (SaaS)
- [ ] Function as a Service
> IaaS rents you the raw infrastructure and you manage the OS and everything above it, so it gives the most control.

## In the shared responsibility model, which item is always your responsibility, in every service type?
- [ ] The physical datacenter
- [ ] The physical network
- [x] Your data, accounts, and identities
- [ ] The physical hosts
> You always own your data, accounts, identities, and devices, no matter the service type. The provider always owns the physical layer.

## A company wants a bigger virtual machine to handle more load. What is this an example of?
- [x] Scaling up (vertical scaling)
- [ ] Scaling out (horizontal scaling)
- [ ] Load balancing
- [ ] Geo replication
> Adding more power to one machine is scaling up, or vertical scaling. Adding more machines is scaling out.

## Which cost type describes an upfront purchase of physical servers?
- [x] Capital expenditure (CapEx)
- [ ] Operational expenditure (OpEx)
- [ ] Consumption based cost
- [ ] Reserved cost
> A large upfront purchase of physical assets is CapEx. The cloud shifts spending to OpEx, paid as you use.

## Which deployment model combines a private datacenter with the public cloud?
- [ ] Public cloud
- [ ] Private cloud
- [x] Hybrid cloud
- [ ] Community cloud
> Hybrid cloud combines public and private so workloads can run in either and move between them.

## What is the correct order of the Azure management hierarchy, from top to bottom?
- [x] Management group, subscription, resource group, resource
- [ ] Subscription, management group, resource, resource group
- [ ] Resource group, subscription, management group, resource
- [ ] Resource, resource group, subscription, management group
> Management groups contain subscriptions, which contain resource groups, which contain resources.

## What protects an application from a single datacenter failure within one region?
- [ ] Region pairs
- [x] Availability zones
- [ ] Resource groups
- [ ] Management groups
> Availability zones are physically separate datacenters inside a region, so spreading across them survives a datacenter failure.

## Which service should you use to run a web application without managing servers?
- [ ] Azure Virtual Machines
- [x] Azure App Service
- [ ] Azure Container Instances
- [ ] Azure Virtual Desktop
> App Service is PaaS for hosting web apps and APIs with no server management, with built in scaling.

## You need a private, dedicated connection to Azure that does not use the public internet. Which service?
- [ ] VPN Gateway
- [x] ExpressRoute
- [ ] VNet peering
- [ ] Azure DNS
> ExpressRoute is a private dedicated line to Azure. VPN Gateway also connects on-premises to Azure, but over the public internet with encryption.

## Which storage service is best for large amounts of unstructured data such as images and backups?
- [x] Blob storage
- [ ] Azure Files
- [ ] Queue storage
- [ ] Table storage
> Blob storage is designed for massive unstructured data like images, video, backups, and logs.

## Which blob access tier has the lowest storage cost for rarely accessed, offline data?
- [ ] Hot
- [ ] Cool
- [ ] Cold
- [x] Archive
> Archive has the lowest storage cost but the highest access cost and retrieval time, for rarely accessed offline data.

## Which redundancy option copies your data to the paired region for the highest resilience?
- [ ] LRS
- [ ] ZRS
- [x] GZRS
- [ ] Snapshot
> Geo zone redundant storage (GZRS) combines zone redundancy in your region with a copy in the paired region, the most resilient option.

## What is the difference between authentication and authorization?
- [x] Authentication proves who you are, authorization decides what you can do
- [ ] Authentication decides what you can do, authorization proves who you are
- [ ] They are the same thing
- [ ] Authentication applies only to devices
> Authentication proves identity, authorization grants permissions. Authentication comes first.

## What is the current name of Azure's cloud identity service, formerly Azure Active Directory?
- [x] Microsoft Entra ID
- [ ] Active Directory Domain Services
- [ ] Microsoft Purview
- [ ] Azure Arc
> Azure Active Directory was renamed Microsoft Entra ID. It is not the same as on-premises Active Directory Domain Services.

## Which feature applies sign in rules based on signals such as user, location, and risk?
- [ ] Single sign on
- [ ] Role based access control
- [x] Conditional Access
- [ ] Multi factor authentication
> Conditional Access evaluates signals like user, device, location, and risk to decide whether and how to allow sign in.

## RBAC grants access by assigning a role at a scope. Which is NOT a valid scope?
- [ ] Management group
- [ ] Subscription
- [ ] Resource group
- [x] Availability zone
> RBAC scopes are management group, subscription, resource group, and resource. An availability zone is not an assignment scope.

## Which tool estimates the cost of Azure services before you deploy them?
- [x] Pricing Calculator
- [ ] TCO Calculator
- [ ] Azure Advisor
- [ ] Cost Management
> The Pricing Calculator estimates the cost of services you plan to deploy. The TCO Calculator compares on-premises with Azure.

## You want to prevent a critical resource from being deleted but still allow edits. What do you use?
- [ ] A ReadOnly lock
- [x] A CanNotDelete lock
- [ ] Azure Policy
- [ ] A tag
> A CanNotDelete lock blocks deletion while allowing changes. A ReadOnly lock blocks both changes and deletion.

## Which service enforces rules such as allowed regions and reports on compliance across your resources?
- [x] Azure Policy
- [ ] Resource locks
- [ ] Microsoft Purview
- [ ] Azure Advisor
> Azure Policy enforces rules on resources and reports which resources are compliant.

## You need to manage servers that run on-premises and in another cloud from Azure. Which service?
- [ ] Azure Migrate
- [x] Azure Arc
- [ ] Azure Monitor
- [ ] ExpressRoute
> Azure Arc extends Azure management and governance to resources outside Azure, including on-premises and other clouds.

## Which tool gives personalized recommendations across cost, security, reliability, and performance?
- [x] Azure Advisor
- [ ] Service Health
- [ ] Azure Monitor
- [ ] Azure Policy
> Azure Advisor analyzes your resources and recommends improvements across those categories.

## Where do you check whether an Azure outage is affecting your specific resources?
- [ ] Azure Advisor
- [x] Azure Service Health
- [ ] Pricing Calculator
- [ ] Microsoft Purview
> Service Health shows the status of Azure services, including outages and planned maintenance, for your subscription and resources.

## Which component of Azure Monitor lets you query and analyze collected log data?
- [ ] Application Insights
- [x] Log Analytics
- [ ] Azure Advisor
- [ ] Service Health
> Log Analytics is the part of Azure Monitor used to query and analyze log data. Application Insights focuses on application performance.

## What is the passing score for the AZ-900 exam?
- [ ] 70 out of 100
- [x] 700 out of 1000
- [ ] 800 out of 1000
- [ ] 600 out of 1000
> AZ-900 uses a scaled score, and you need 700 on a scale that goes up to 1000 to pass.

## Which serverless option runs small pieces of event driven code and charges only while it runs?
- [ ] Azure Virtual Machines
- [ ] Azure App Service
- [x] Azure Functions
- [ ] Azure Kubernetes Service
> Azure Functions runs event driven code on demand, and you pay only for the time it executes.
