# Task 5 - Northstar Attack Surface Diagram

```mermaid
flowchart TD
    A["Northstar Learning<br/>Approved Scope"]

    A --> B["northstar.test<br/>10.44.20.10"]
    A --> C["www.northstar.test<br/>/"]
    A --> D["api.northstar.test<br/>10.44.20.20"]
    A --> E["portal.northstar.test<br/>10.44.20.30"]
    A --> F["docs.northstar.test"]

    C -->|"CNAME + HTTP 301"| B
    F -->|"CNAME"| G["help.vendor.invalid<br/>External provider - Out of Scope"]

    B --> B1["/"]
    B --> B2["/search?q=course"]
    B --> B3["/search?q=network"]
    B --> B4["/assets/site.css<br/>Static asset"]

    D --> D1["/health<br/>HTTP 200"]
    D --> D2["/v1/catalog?page=1<br/>Unverified"]

    E --> E1["/login<br/>Unverified"]

    F --> F1["/guides<br/>HTTP 200"]

    B1:::observed
    D1:::observed
    F1:::observed
    B2:::unknown
    B3:::unknown
    B4:::asset
    D2:::unknown
    E1:::unknown

    classDef observed fill:#d9ead3,stroke:#38761d,color:#000
    classDef unknown fill:#fff2cc,stroke:#bf9000,color:#000
    classDef asset fill:#cfe2f3,stroke:#3d85c6,color:#000
