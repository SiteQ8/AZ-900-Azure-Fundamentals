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
- [ ] Geo-replication
> Adding more power to one machine is scaling up, or vertical scaling. Adding more machines is scaling out.

## Which cost type describes an upfront purchase of physical servers?
- [x] Capital expenditure (CapEx)
- [ ] Operational expenditure (OpEx)
- [ ] Consumption-based cost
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
> Each availability zone is one or more datacenters, separate from the other zones of the region, so an app spread across them survives the failure of a datacenter.

## Which service should you use to run a web application without managing servers?
- [ ] Azure Virtual Machines
- [x] Azure App Service
- [ ] Virtual Machine Scale Sets
- [ ] Azure Virtual Desktop
> App Service is PaaS for hosting web apps and APIs with no server management and with built-in scaling.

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
> Geo-zone-redundant storage (GZRS) combines zone redundancy in your region with a copy in the paired region, the most resilient option.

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

## Which feature applies sign-in rules based on signals such as user, location, and risk?
- [ ] Single sign-on
- [ ] Role-based access control
- [x] Conditional Access
- [ ] Multifactor authentication
> Conditional Access evaluates signals like user, device, location, and risk to decide whether and how to allow sign-in.

## RBAC grants access by assigning a role at a scope. Which is NOT a valid scope?
- [ ] Management group
- [ ] Subscription
- [ ] Resource group
- [x] Availability zone
> RBAC scopes are management group, subscription, resource group, and resource. An availability zone is not an assignment scope.

## Which tool estimates the cost of Azure services before you deploy them?
- [x] Pricing Calculator
- [ ] Azure Monitor
- [ ] Azure Advisor
- [ ] Cost Management
> The Pricing Calculator estimates the cost of services you plan to deploy. Cost Management shows and controls what you already spend.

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

## Which serverless option runs small pieces of event-driven code and charges only while it runs?
- [ ] Azure Virtual Machines
- [ ] Azure App Service
- [x] Azure Functions
- [ ] Azure Kubernetes Service
> Azure Functions runs event-driven code on demand, and you pay only for the time it executes.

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
> A private endpoint gives the service a private IP inside your VNet so its traffic stays off the public internet. Turn off public network access on the service as well, because the endpoint does not always close it.

## Which is an example of passwordless authentication?
- [ ] A long, complex password
- [x] Signing in with Windows Hello or a security key
- [ ] A password plus a security question
- [ ] A password saved in a browser
> Passwordless sign-in uses something you have, together with something you are or know, such as Windows Hello, the Authenticator app, or a security key.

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

## Which performance tier of a storage account uses solid-state disks for low latency?
- [ ] Standard
- [x] Premium
- [ ] Archive
- [ ] Cool
> Premium storage runs on solid-state disks for low latency, while Standard runs on hard disks for general workloads.

## A company wants to migrate gradually and keep sensitive data on-premises while scaling in the cloud. Which model?
- [ ] Public cloud
- [ ] Private cloud
- [x] Hybrid cloud
- [ ] Community cloud
> Hybrid cloud keeps some workloads private while using the public cloud for scale, and supports gradual migration.

## Automatically adjusting capacity up and down as demand changes is called what?
- [ ] Scaling up
- [x] Elasticity
- [ ] Redundancy
- [ ] Load balancing
> Elasticity is scaling automatically with demand, so you pay for what you actually need at any moment.

## What does high availability provide?
- [x] Services that stay running with minimal downtime
- [ ] Lower storage cost
- [ ] Faster data entry
- [ ] Automatic code writing
> High availability keeps services running with minimal downtime, often backed by a service level agreement.

## Which service orchestrates and manages many containers at scale?
- [ ] Azure Container Instances
- [x] Azure Kubernetes Service
- [ ] Azure App Service
- [ ] Azure Functions
> AKS is managed Kubernetes for orchestrating many containers. Container Instances runs a single container.

## Which service is a group of identical, load-balanced VMs that scale automatically?
- [x] Virtual Machine Scale Sets
- [ ] Availability sets
- [ ] Availability zones
- [ ] Resource groups
> Virtual Machine Scale Sets provide a set of identical VMs that scale out and in automatically with demand.

## What is the main purpose of an availability set?
- [x] Spread VMs across fault and update domains to avoid downtime inside a datacenter
- [ ] Copy data to another region
- [ ] Estimate cost before deployment
- [ ] Encrypt traffic to on-premises
> An availability set spreads VMs across fault and update domains so hardware failure or maintenance does not take them all down.

## Why does Azure link two regions as a region pair?
- [x] For resilience, including staggered updates and disaster recovery
- [ ] To lower the price of storage
- [ ] To provide single sign-on
- [ ] To manage tags
> Region pairs improve resilience, with updates rolled out to one region at a time and replication for disaster recovery. Some newer regions have no pair and rely on availability zones.

## What is the purpose of a management group?
- [x] Organize and apply governance across multiple subscriptions
- [ ] Hold the files of one application
- [ ] Estimate total cost of ownership
- [ ] Store unstructured data
> Management groups sit above subscriptions and let you apply governance, like policy, across many of them at once.

## What are tags used for in Azure?
- [x] Labeling resources to organize them and report on cost
- [ ] Encrypting data at rest
- [ ] Connecting virtual networks
- [ ] Blocking deletion of resources
> Tags are name and value labels you attach to resources to organize them and to break down cost by things like project or department.

## Which tool lets you set a budget and get alerts as you approach a spending limit?
- [x] Microsoft Cost Management
- [ ] Pricing Calculator
- [ ] Azure Advisor
- [ ] Azure Monitor
> Microsoft Cost Management analyzes spending and lets you set budgets with alerts. The Pricing Calculator only estimates in advance.

## What does serverless mean?
- [ ] The application runs without a server anywhere
- [x] The provider runs and scales the servers, and you usually pay for what runs
- [ ] You rent virtual machines and patch them yourself
- [ ] The application runs only on your own computer
> The servers still exist, but running and scaling them is the provider's work, and you bring only your code or container. Azure Functions is an example.

## Which service helps you govern and understand your data, including classification?
- [x] Microsoft Purview
- [ ] Azure Policy
- [ ] Microsoft Defender for Cloud
- [ ] Azure Monitor
> Microsoft Purview governs data across the organization, including classification and lineage.

## What is Azure Cloud Shell?
- [x] A browser-based shell with Azure tools preinstalled, running CLI or PowerShell
- [ ] A physical device for moving data
- [ ] A private network connection
- [ ] A storage redundancy option
> Cloud Shell is a browser-based shell with the Azure command-line tools already installed, in either Bash with CLI or PowerShell.

## Which part of Azure Monitor focuses on the performance and behavior of your applications?
- [ ] Log Analytics
- [x] Application Insights
- [ ] Service Health
- [ ] Azure Advisor
> Application Insights monitors application performance and behavior. Log Analytics is for querying collected log data.

## Which service monitors your security posture and gives a secure score?
- [x] Microsoft Defender for Cloud
- [ ] Azure Advisor
- [ ] Microsoft Purview
- [ ] Azure Policy
> Microsoft Defender for Cloud assesses your security posture, provides a secure score, and protects workloads.

## What does single sign-on (SSO) allow?
- [x] Signing in once to access many applications
- [ ] Using two passwords for one app
- [ ] Encrypting a virtual network
- [ ] Storing files offline
> Single sign-on lets a user authenticate once and then access many applications without signing in again.

## Which Microsoft Entra service lets guests, partners and the customers of your app sign in?
- [ ] Microsoft Entra Domain Services
- [x] Microsoft Entra External ID
- [ ] Role-based access control
- [ ] Conditional Access
> External ID covers business-to-business (B2B) sign-in for guests and partners, and sign-in for the customers of your app. The older service for customers is Azure AD B2C, which has not been sold to new customers since 1 May 2025.

## You must move a very large amount of data to Azure where the network would be too slow. What do you use?
- [x] Azure Data Box
- [ ] AzCopy
- [ ] Azure DNS
- [ ] Azure Advisor
> Azure Data Box is a physical appliance Microsoft ships to you to move very large amounts of data offline.

## Which service assesses and migrates on-premises servers, databases, and apps to Azure?
- [x] Azure Migrate
- [ ] Azure Arc
- [ ] Azure Monitor
- [ ] Azure Policy
> Azure Migrate provides a central place to assess and migrate servers, databases, and applications to Azure.

## What is the core idea of Zero Trust?
- [x] Never trust automatically, always verify, and assume breach
- [ ] Trust everything inside the corporate network
- [ ] Remove all passwords
- [ ] Store three copies of data
> Zero Trust verifies every request explicitly, grants least privilege, and assumes a breach could already have happened.

## What does the defense in depth model do?
- [x] Layers multiple protections so if one fails the next still holds
- [ ] Uses a single strong firewall
- [ ] Replaces authentication with authorization
- [ ] Lowers the cost of storage
> Defense in depth uses layered protections across identity, network, compute, application, and data.

## What is Azure Resource Manager?
- [x] The deployment and management layer that all Azure requests pass through
- [ ] A tool to estimate cost
- [ ] A type of storage account
- [ ] A monitoring dashboard
> Azure Resource Manager is the layer that handles every request from the portal, CLI, PowerShell, or templates, and enforces access control.

## Which is a simpler language for Azure infrastructure as code that compiles to ARM templates?
- [x] Bicep
- [ ] Kubernetes
- [ ] PowerShell
- [ ] AzCopy
> Bicep is a more readable language for declaring Azure resources, and it compiles down to ARM templates.

## Which storage service is best for mounting a shared drive across machines?
- [ ] Blob storage
- [x] Azure Files
- [ ] Queue storage
- [ ] Table storage
> Azure Files provides fully managed file shares you can mount like a network drive. Blob is for unstructured object data.

## Which storage service is designed for messages passed between application components?
- [ ] Blob storage
- [ ] Azure Files
- [x] Queue storage
- [ ] Disk storage
> Queue storage holds messages that application components exchange, which helps decouple parts of a system.

## Which service delivers a full virtual desktop from Azure to any device?
- [x] Azure Virtual Desktop
- [ ] Azure App Service
- [ ] Azure Functions
- [ ] Azure Container Instances
> Azure Virtual Desktop provides desktop and app virtualization running in Azure, delivered to any device.
