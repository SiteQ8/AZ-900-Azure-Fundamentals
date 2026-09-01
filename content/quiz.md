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

## A company runs a steady workload for the next three years and wants the lowest price. Which option?
- [ ] Pay as you go
- [x] A reservation
- [ ] Spot pricing
- [ ] A free account
> A reservation commits to one or three years for a large discount, ideal for steady, predictable workloads.

## Which pricing option best fits a batch job that can be interrupted and resumed?
- [ ] Reservation
- [x] Spot pricing
- [ ] Pay as you go
- [ ] Azure Hybrid Benefit
> Spot pricing offers deep discounts on spare capacity for workloads that tolerate interruption, such as batch processing.

## What does the Azure Hybrid Benefit let you do?
- [x] Reuse existing Windows Server or SQL Server licenses to lower cost
- [ ] Get a free virtual machine each month
- [ ] Combine two subscriptions into one bill
- [ ] Move data between regions for free
> The Azure Hybrid Benefit reduces cost by letting you apply licenses you already own.

## You want a database service to be reachable only from inside your virtual network, not the internet. What do you use?
- [ ] A public endpoint
- [x] A private endpoint
- [ ] A VPN Gateway
- [ ] Azure DNS
> A private endpoint gives the service a private IP inside your VNet so its traffic stays off the public internet.

## Which is an example of passwordless authentication?
- [ ] A long, complex password
- [x] Signing in with Windows Hello or a security key
- [ ] A password plus a security question
- [ ] A password saved in a browser
> Passwordless sign in uses something you have and something you are, such as Windows Hello, the Authenticator app, or a security key.

## Which resource is required when you create a virtual machine?
- [ ] An Azure Policy assignment
- [ ] A management group
- [x] A network interface and a virtual network
- [ ] A resource lock
> A VM needs supporting resources including a size, disks, and a network interface connected to a virtual network and subnet.

## You need to host a web API with the least infrastructure to manage. Which service fits best?
- [ ] A virtual machine
- [x] Azure App Service
- [ ] Azure Kubernetes Service
- [ ] Azure Data Box
> App Service is managed hosting for web apps and APIs, so you manage the least infrastructure.

## What does Microsoft Entra Domain Services provide?
- [x] Managed domain join and group policy without running domain controllers
- [ ] A private connection to Azure
- [ ] A place to store unstructured data
- [ ] A tool to estimate cost
> Entra Domain Services offers managed domain services in Azure so you do not build and patch your own domain controllers.

## Which storage performance tier uses solid state disks for low latency?
- [ ] Standard
- [x] Premium
- [ ] Archive
- [ ] Cool
> Premium storage runs on solid state disks for low latency, while Standard runs on hard disks for general workloads.

## A company wants to migrate gradually and keep sensitive data on-premises while scaling in the cloud. Which model?
- [ ] Public cloud
- [ ] Private cloud
- [x] Hybrid cloud
- [ ] Community cloud
> Hybrid cloud keeps some workloads private while using the public cloud for scale, and supports gradual migration.
