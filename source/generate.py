from pathlib import Path
from dataclasses import dataclass
from html import escape as h
import csv
import json
import re
import shutil
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont

work = Path(__file__).parent
out = (work.parent.parent if work.name == "source" else work.parent / "Shebayan_Portfolio")
hub_slug = "shebayantechnology-software-portfolio"
hub = out / hub_slug
site = hub / "docs"
assets = site / "assets"
study_root = site / "studies"
gh = "https://github.com/ThisRobiul"
brand = "https://shebayantechnology.com/"
base = "https://thisrobiul.github.io/" + hub_slug + "/"
base_confirmed = "--published" in sys.argv
hub_fallback = {"crm","booking","lms"} if "--hub-fallback" in sys.argv else set()
demos = {"erp-pos":"https://pos.shebayantechnology.com/","ecommerce":"https://shop.shebayantechnology.com/"}
related = {"mobile-app":(gh+"/kss-case-study","Kahaloo Smart Seba Android and web portfolio"),"lms":(gh+"/tuki-learns","Tuki learning PWA reference"),"web-platform":(gh+"/portfolio","Robiul Islam’s static portfolio reference")}
detail_rows = {a[0]:a[1:] for a in (line.split("|") for line in (work/"details.txt").read_text().splitlines())}
states = {a[0]:a[1:] for a in (line.split("|") for line in (work/"transitions.txt").read_text().splitlines())}
schemas = {a[0]:a[1:] for a in (line.split("|") for line in (work/"schema.txt").read_text().splitlines())}
scope_by_title = json.loads((work/"scope.json").read_text())
palette = ["#197c73","#ac6445","#5868a5","#3c828a","#4a8574","#7465a1","#3e648c","#557bc0","#874f7b","#437b68","#a1683c","#665c9b","#a3554b","#53815b"]

def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip()+"\n",encoding="utf-8")

def dump(path, data):
    write(path,json.dumps(data,indent=2,ensure_ascii=False))

@dataclass
class Study:
    number: int
    slug: str
    title: str
    category: str
    audience: str
    problem: str
    headline: str
    view: str
    panel: str
    rows: list
    roles: str
    components: list
    tables: list
    actor: str
    endpoint: str
    sample: dict
    result: str
    decision: str
    steps: list
    tradeoff: str
    bengali: str
    screen: str
    integrity: str
    tests: list
    acceptance: str
    scope: list
    stack: str
    risks: str
    principle: str
    handoff: str
    columns: list
    checks: list

    @property
    def repo(self):
        return "shebayan-" + self.slug + "-case-study"

    @property
    def status(self):
        return "Demo · sample data" if self.slug in demos else "Concept / Architecture Study"

    @property
    def repo_url(self):
        return gh + "/" + self.repo

    @property
    def public_docs(self):
        if self.slug in hub_fallback:
            return gh + "/" + hub_slug + "/tree/main/case-studies/" + self.repo
        return self.repo_url

    @property
    def url(self):
        return base + "studies/" + self.repo + "/"

    @property
    def alt(self):
        return self.title + " cover showing " + self.view.lower() + " and " + self.panel.lower() + "."

    @property
    def evidence(self):
        if self.slug=="erp-pos":
            return "The live demo entrance and linked public README were inspected. The README documents Python WSGI, SQLite, role-specific sample workspaces and posting/report regression coverage. The proposed extensions below are separate from the demonstrated release."
        if self.slug=="ecommerce":
            return "The live Studio Edit storefront and linked public README were inspected. The README documents a single-store Python/SQLite COD demo. Online payments, reservations across online payment modes and courier integrations are proposed."
        if self.slug in related:
            return "This reference design draws on a related public project. The related project does not verify this design’s complete scope."
        return "This is a design proposal. Screens and records are illustrative. Product integration, load and user acceptance tests are pending implementation."

def parse():
    studies=[]
    lines=(work/"studies.txt").read_text().splitlines()
    for i in range(0,len(lines),9):
        slug,title,cat,audience,problem,headline,view,panel,rows=lines[i].split("|")
        role,components,tables,api,decision,steps,trade,bn=lines[i+1:i+9]
        actor,endpoint,example,result=api.split("|")
        example={k:int(v) if v.isdecimal() else v for k,v in (item.split("=",1) for item in example.split(";"))}
        screen,integrity,tests,acceptance,scope,stack,risks,principle,handoff=detail_rows[slug]
        schema=schemas[slug]
        studies.append(Study(i//9+1,slug,title,cat,audience,problem,headline,view,panel,rows.split("~"),role,
            components.split("|"),tables.split("|"),actor,endpoint,example,result,decision,steps.split(";"),trade,bn,
            screen,integrity,tests.split(";"),acceptance,scope.split(";"),stack,risks,principle,handoff,[v.split(",") for v in schema[:4]],schema[4:]))
    return studies

studies=parse()

def font(size,kind="sans"):
    paths={"sans":"/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf","bold":"/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
           "serif":"/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf","mono":"/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"}
    return ImageFont.truetype(paths[kind],size)

def wrapped(draw, content, face, max_width):
    result, line=[], ""
    for word in content.split():
        proposal=(line+" "+word).strip()
        if line and draw.textlength(proposal,font=face)>max_width:
            result.append(line)
            line=word
        else:
            line=proposal
    return result+[line]

def workflow_image(study,p):
    im=Image.new("RGB",(1020,560),"#edf2f3")
    d=ImageDraw.Draw(im)
    accent=palette[study.number-1]
    d.rounded_rectangle((29,26,991,534),14,fill="#fff",outline="#c2d2d7",width=2)
    d.rounded_rectangle((29,26,991,94),14,fill="#152b40")
    d.rectangle((29,72,991,94),fill="#152b40")
    d.text((54,48),study.view,font=font(26,"bold"),fill="white")
    d.text((776,51),"Design concept",font=font(18),fill="#cae9e4")
    d.text((60,125),study.panel,font=font(30,"bold"),fill="#142c40")
    for i,row in enumerate(study.rows):
        y=183+i*77
        d.rounded_rectangle((60,y,959,y+60),8,fill="#f2f6f7",outline="#dce6e9")
        d.ellipse((82,y+19,104,y+41),fill=accent)
        d.text((127,y+16),row,font=font(22),fill="#1b3549")
        mark="Sample" if i<len(study.rows)-1 else study.result.replace("_", " ").title()
        d.text((927,y+20),mark,font=font(15,"mono"),fill="#38596a",anchor="ra")
    im.save(p,optimize=True)

def cover(study,p):
    im=Image.new("RGB",(1200,630))
    d=ImageDraw.Draw(im)
    accent=palette[study.number-1] if study else "#197c73"
    dark=(15,33,51)
    light=(30,68,76) if study is None else (30,52,71)
    for y in range(630):
        t=y/630
        d.line((0,y,1200,y),fill=tuple(int(a*(1-t)+b*t) for a,b in zip(dark,light)))
    for x in range(655,1200,37):
        d.line((x,0,x,630),fill="#293e4e")
    d.rounded_rectangle((62,56,96,90),6,fill="#c7f0e3")
    d.text((79,74),"S",anchor="mm",font=font(18,"bold"),fill="#142f40")
    d.text((109,58),"Shebayan technology",font=font(23,"bold"),fill="#f2faf9")
    d.rectangle((64,137,112,141),fill="#91d6bc")
    d.text((64,161),(study.category if study else "ENGINEERING PORTFOLIO").upper(),font=font(15,"mono"),fill="#a5d8cc")
    title=study.title if study else "Software engineering case studies"
    face=font(51,"serif")
    for i,line in enumerate(wrapped(d,title,face,545)):
        d.text((62,205+61*i),line,font=face,fill="#fff")
    subtitle=study.headline if study else "Fourteen studies by Robiul Islam."
    for i,line in enumerate(wrapped(d,subtitle,font(22),500)):
        d.text((64,444+28*i),line,font=font(22),fill="#dcebea")
    d.text((64,558),study.status if study else "Public portfolio",font=font(16,"bold"),fill="#bfeddb")
    box=(627,133,1139,506)
    d.rounded_rectangle(box,16,fill="#eaf2f1",outline="#94b9bd",width=2)
    if study:
        demo=work/"references"/(study.slug+".jpg")
        original=demo.exists()
        tile=demo if original else assets/("workflow-"+study.slug+".png")
        im2=Image.open(tile).convert("RGB")
        im2.thumbnail((478,296))
        im.paste(im2,(883-im2.width//2,307-im2.height//2))
        d.text((647,475),"Published demo screenshot" if original else "Design concept",font=font(14,"mono"),fill="#254958")
    else:
        tags=[("ERP / POS","Posting integrity"),("E-Commerce","Checkout and orders"),("Mobile","Offline synchronization"),("LMS","Enrollment and progress")]
        for i,(a,b) in enumerate(tags):
            x=650+(i%2)*235
            y=154+(i//2)*158
            d.rounded_rectangle((x,y,x+217,y+139),10,fill="#f8fbfb",outline="#bed3d5")
            d.ellipse((x+17,y+16,x+40,y+39),fill=accent)
            d.text((x+17,y+62),a,font=font(22,"bold"),fill="#142f40")
            d.text((x+17,y+98),b,font=font(15),fill="#324f60")
    im.save(p,optimize=True)

def diagram_png(study,path):
    nodes=study.components
    dot="""digraph { graph [bgcolor="transparent",rankdir=LR,pad=0.20,nodesep=0.18,ranksep=0.35];
    node [shape=box,style="rounded,filled",fillcolor="#e7f3f0",color="#83ada7",fontname="DejaVu Sans",fontsize=15,margin=".2,.13"];
    edge [color="#416577",arrowsize=.72]; """
    for i,name in enumerate(nodes):
        dot+=f'n{i} [label={json.dumps(name)}]; '
    dot+="n0 -> n1; n1 -> n2; n1 -> n3; }"
    subprocess.run(["dot","-Tpng","-Gdpi=140","-o",str(path)],input=dot,text=True,check=True)
    return dot

def state_model(slug):
    *paths, note = states[slug]
    seen = set()
    lines = ["stateDiagram-v2", "    [*] --> " + paths[0].split(">")[0]]
    for path in paths:
        parts = path.split(">")
        for before, after in zip(parts, parts[1:]):
            if (before, after) not in seen:
                seen.add((before, after))
                lines.append(f"    {before} --> {after}")
    return "\n".join(lines)

def mermaid(study):
    a,b,c,d=study.components
    tabs=study.tables
    erd=["erDiagram"]+[f"    {tabs[0].upper()} ||--o{{ {name.upper()} : relates_to" for name in tabs[1:]]
    for name,cols in zip(tabs,study.columns):
        erd+=["    "+name.upper()+" {","        uuid id PK"]+[f"        {'int' if any(k in col for k in ['quantity','paisa','version','delta','dispatched','received','score']) else 'string'} {col}" for col in cols]+["    }"]
    return {
      "architecture":f'flowchart LR\n    A["{a}"] --> B["{b}"]\n    B --> C["{c}"]\n    B --> D["{d}"]',
      "database-erd":"\n".join(erd),
      "data-flow":"flowchart TD\n"+"\n".join(f'    S{i}["{x}"]'+ (f" --> S{i+1}" if i<3 else "") for i,x in enumerate(study.steps)),
      "sequence-diagram":f'sequenceDiagram\n    actor U as {study.actor.replace("_"," ").title()}\n    participant A as {b}\n    participant S as {c}\n    U->>A: POST /v1/{study.endpoint}\n    A->>S: Check scope, key and current state\n    alt First valid write\n        S-->>A: Commit and return {study.result}\n    else Same key and payload\n        S-->>A: Return recorded result\n    else Version or payload conflict\n        S-->>A: Reject update\n    end\n    A-->>U: Record, replay or conflict',
      "deployment":f'flowchart TD\n    P["Browser or client"] --> E["Public edge and TLS"]\n    E --> A["{b} runtime"]\n    A --> D["Private data store"]\n    A --> W["Restricted worker"]\n    D --> S["Encrypted backup"]',
      "state":state_model(study.slug)
    }

def fence(lang,t):
    return "\n```"+lang+"\n"+t+"\n```\n"

def links(names,root="docs/"):
    return " · ".join(f"[{name.replace('-', ' ').title()}]({root}{name}.md)" for name in names)

def related_md(s):
    if s.slug in related:
        url,label=related[s.slug]
        return f"Public reference project: [{label}]({url})."
    return ""

def primary_link(s):
    if base_confirmed:
        return f"[Read the case study]({s.url})"
    return f"[Read the case study]({s.repo_url})"

def linkedin(s):
    copy=f"""{s.problem}

{s.title} — {s.status}.

{s.headline} The study explains how to {s.principle} and examines this trade-off: {s.tradeoff}

{primary_link(s)}
"""
    bn=f"""{s.bengali}

প্রজেক্টের অবস্থা: {'নমুনা ডেটাসহ ডেমো' if s.slug in demos else 'প্রস্তাবিত আর্কিটেকচার'}।

{primary_link(s)}
"""
    return f"# LinkedIn post\n\n## English\n\n{copy}\n## বাংলা\n\n{bn}"

def role_parts(sentence):
    verbs = r"records|approves|reconciles|assigns|manages|packs|works|maintains|coordinates|views|sees|reports|edits|reviews|publishes|tracks|handles|reads|submits|decides|configures|prepares|controls|writes|updates|settles|takes|requests"
    match = re.match(rf"^(.+?) ((?:{verbs}) .+)$", sentence, re.I)
    return match.groups() if match else sentence.split(" ",1)

def generate_repo(s):
    repo=out/s.repo
    files={}
    diag=mermaid(s)
    fields=", ".join("`"+key+"`" for key in s.sample)
    payload=json.dumps(s.sample,indent=2)
    response={"id":"synthetic-101","state":s.result,"version":1}
    role_rows=[]
    for role in s.roles.rstrip(".").split(". "):
        label,action=role_parts(role)
        role_rows.append(f"| {label} | {action} | Assigned scope and permitted operation only |")
    features=[]
    verbs=["Configure","Operate","Review","Control","Reconcile","Audit"]
    for i,scope in enumerate(s.scope):
        features.append(f"| {s.slug.upper()}-{i+1:02} | {scope} | {s.handoff.split(' → ')[min(i,len(s.handoff.split(' → '))-1)].title()} | Scope and state must be valid | {verbs[i]} the scoped record; unauthorized or invalid transitions return an actionable error. |")
    test_rows=["| Unit | Apply domain rule at valid, minimum and invalid values | "+s.acceptance+" |",
               f"| Integration | {s.checks[1]} | Denied. No protected state changes. |",f"| API | {s.checks[0]} | {s.checks[2]} |",
               "| UI | Navigate the primary flow at 390px with keyboard and visible feedback | Controls remain reachable and outcomes are announced. |",
               f"| E2E | {' → '.join(s.steps)} | {s.checks[3]} |",
               f"| Concurrency | {s.tests[1]} | The domain constraint remains true and the rejected operation leaves no partial state. |",
               "| Recovery | Stop the worker after commit and replay after restart | Effects are retried without duplicate records. |",
               "| UAT | Operator reviews final record and history | Business owner signs off against acceptance statement. |"]
    mvp="; ".join(s.scope[:3])
    later="; ".join(s.scope[3:])
    files["overview"]=f"""**Status:** {s.status}

**Intended users:** {s.audience}

**Objective:** {s.headline} The design aims to {s.principle}.

{s.evidence}

{s.bengali}

{related_md(s)}
"""
    files["problem-statement"]=f"""## Workflow constraint

{s.problem}

The key handoff is **{s.handoff}**. The system must preserve enough context after each transition for the next operator to validate what happened.

## Where failure matters

{s.risks[0].upper()+s.risks[1:]} can affect authoritative records or operator trust. In a role play, ask users to perform a recovery scenario before approving the interaction design.

## Acceptance outcome

{s.acceptance}
"""
    files["requirements"]=f"""## Functional requirements

| ID | Module | Primary role | Preconditions | Behaviour and acceptance |
| --- | --- | --- | --- | --- |
{chr(10).join(features)}

Primary operation requires a scoped actor, valid fields ({fields}) and a valid state. The service shall reject an invalid payload, a stale version or missing permissions without committing business effects. Repeat the command with its original request key to retrieve its result where replay is supported.

### Feature acceptance scenarios

{chr(10).join(f"- {x}." for x in s.tests)}

### Scope inventory

{chr(10).join(f"- {x}" for x in scope_by_title.get(s.title,s.scope))}

## Non-functional requirements

- **Performance:** Index the operator’s scoped search path and measure list and posting latency using a representative test fixture. Establish numeric budgets during discovery.
- **Reliability:** Persist domain writes atomically. Introduce a durable outbox for job delivery that crosses the transaction boundary.
- **Availability and recovery:** Carry out a staged backup restore and verify persisted records and authorization before approving production cutover.
- **Accessibility and localization:** Support keyboard-only navigation, accessible names and status announcements. Format locale-specific amounts and dates according to the operator’s configured locale.
- **Maintainability:** Keep domain transitions behind a service interface with targeted input contracts and versioned migrations.
- **Observability:** Record operation outcomes and latency with correlation IDs and alert on failed jobs or inconsistent projections. Apply purpose-specific retention.
"""
    files["system-architecture"]=f"""## Component boundary

{fence("mermaid",diag["architecture"])}
| Component | Ownership |
| --- | --- |
| {s.components[0]} | Collects role-scoped inputs and presents the result. |
| {s.components[1]} | Authorizes the operation, validates state and coordinates the write. |
| {s.components[2]} | Owns transactions and canonical records for this case study. |
| {s.components[3]} | Receives scoped work or reads committed records, with independent retries when necessary. |

**Technology decision:** {s.stack}

**Write path:** {s.decision}

**Scale:** Keep the authoritative domain store in one transaction boundary. Optimize read-heavy reporting with a scoped projection and add background capacity for external work when measured load warrants it.
"""
    files["database-design"]=f"""## Reference relational model

{fence("mermaid",diag["database-erd"])}
| Table | Primary key | Domain fields |
| --- | --- | --- |
{chr(10).join(f"| `{t}` | `id` | {', '.join(c)} |" for t,c in zip(s.tables,s.columns))}

**Constraints and indexes:** {s.checks[0].rstrip(';')}. {s.integrity}

Use a stable primary key for each row and foreign keys for the modeled parent relationships. Materialize foreign key columns from the child reference fields where the business association is direct. Canonical rule, period, device and deployment metadata may be independently owned in a full model. Prevent cross-tenant foreign references with scope-aware keys or equivalent constraints. Use staged additive migrations, backfill fixtures, validate constraints and deploy readers before removing any legacy fields.
"""
    files["api-design"]=f"""## Proposed API contract

| Method | Path | Purpose | Authorization |
| --- | --- | --- | --- |
| POST | `/v1/{s.endpoint}` | Submit the primary domain operation | Scoped {s.actor.replace('_',' ')} role |
| GET | `/v1/{s.endpoint}/{{id}}` | Read one domain result | Record ownership or assigned access |
| GET | `/v1/{s.endpoint}?cursor={{cursor}}` | List accessible records | Scoped collection access |

Send JSON and an application-scoped `Idempotency-Key` on retryable POST requests. Validate {fields} and expected state under the authorized scope. Persist the operation key and result within the business transaction where applicable. For collection routes, use an opaque cursor over a stable ordering key and return at most 50 rows by default. Apply limits per principal and tenant. Return 429 with a retry delay when throttled.

| HTTP status | Meaning |
| --- | --- |
| 201 | New record committed |
| 200 | Authorized read or replay of the same completed request |
| 401 | No valid session |
| 403 | Principal lacks operation permission |
| 404 | Record unavailable within the caller’s scope |
| 409 | State conflict or reused key with different input |
| 422 | Syntactically valid JSON with a rejected domain value |

### Synthetic request
{fence("json",payload)}
### Synthetic response
{fence("json",json.dumps(response,indent=2))}
"""
    files["user-roles"]=f"""## Role permissions

| Role label | Permitted work | Boundary |
| --- | --- | --- |
{chr(10).join(role_rows)}

Apply tenant or team scope to queries and enforce record-level assignment in the service. Verify permissions after transfers or role changes. UI visibility supports comprehension, and server authorization controls access.
"""
    files["workflows"]=f"""## Primary flow

{chr(10).join(f"{i+1}. {x}." for i,x in enumerate(s.steps))}

### Business process
{fence("mermaid",diag["data-flow"])}
### Request and retry
{fence("mermaid",diag["sequence-diagram"])}
### Domain lifecycle
{fence("mermaid",diag["state"])}
{states[s.slug][-1]}
"""
    files["ui-ux-design"]=f"""## Primary surfaces

{s.screen}

![{s.view} design concept](../assets/wireframes/workflow.png)

| State | Required interaction |
| --- | --- |
| Empty | Explain what the operator must create or select first. |
| Loading | Keep headings and labels visible and indicate the pending operation. |
| Validation error | Preserve the draft and attach a message to the relevant field. |
| Conflict | Show the current state and an explicit reload or review action. |
| Completion | Show the durable reference and the next authorized action. |

Use compact tables on wide screens, labeled cards on narrow screens, visible focus and headings in a navigable order. Provide a search or filter where operators may have many records. Require confirmation for irreversible business actions with a preview of their effects.
"""
    files["security"]=f"""## Defensive design

- **Authentication:** Use a server-managed session or short-lived access token appropriate for the client and a revocable refresh mechanism.
- **Authorization:** {s.integrity}
- **Exposure:** Scope the API and screens to each role. Check this explicit denial scenario: {s.checks[1]}.
- **Sensitive data:** Limit payload fields and exports to operational need. Restrict backups, avoid raw payloads in logs and apply authorized retention.
- **Validation:** Validate input size, types, limits and enum values server-side. Use parameterized persistence and controlled rendering of rich text.
- **Transport and secrets:** Enforce HTTPS, use environment-managed secrets, restrict service identities, isolate the data tier and scope deployment access.
- **Audit:** Log business state transitions, changes to access policy and sensitive operations with a correlation ID and scoped actor reference.
- **Review reference:** [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) informs release acceptance. Domain-specific regulatory obligations require separate verification.
"""
    files["testing"]=f"""## Proposed acceptance matrix

| Layer | Scenario | Expected outcome |
| --- | --- | --- |
{chr(10).join(test_rows)}

### Domain checks

{chr(10).join(f"- {t}." for t in s.tests)}

### Evidence

{s.evidence} The portfolio audit covers documentation and the portfolio website. The matrix above is a plan for product acceptance.
"""
    files["deployment"]=f"""## Proposed deployment

{fence("mermaid",diag["deployment"])}
Use local fixtures in development and a separate synthetic staging environment. In CI validate contracts and migrations, then build a versioned artifact and promote it after product checks. Containerize where appropriate to the runtime. Use a controlled migration window, rollback artifact and verified backup. Track the age of queued work, rejected commands and state conflicts for the primary workflow. Verify permission boundaries and record reconciliation before enabling full traffic.

**Environment boundary:** {s.evidence}
"""
    files["technical-decisions"]=f"""## Decision record

**Workflow:** {s.headline}

{s.decision}

**Trade-off:** {s.tradeoff}

**Technology:** {s.stack}

**Revisit trigger:** Reconsider the design when acceptance shows that it cannot {s.principle}, or when measured throughput or regulatory requirements justify a different model.
"""
    files["roadmap"]=f"""## Milestones

| Phase | Work | Exit condition |
| --- | --- | --- |
| Discovery | Confirm roles, exception boundaries and the current handoff | Walk through {' → '.join(s.steps).lower()} with representative operators |
| Design | Prototype {s.view.lower()} and {s.panel.lower()} | Review on small and large screens with keyboard-only navigation |
| MVP | {mvp} | Primary acceptance criteria pass with synthetic records |
| Release readiness | Replay, concurrent writes, permissions and backup restore | Confirm the source-of-truth record after each exception |
| Expansion | {later} | Approve scope and integration ownership before implementation |
| Maintenance | Monitor errors and verify recovery routinely | Document incident and change ownership |

{s.evidence}
"""
    files["limitations"]=f"""## Status and open decisions

{s.evidence}

Expected engineering challenges include {s.risks}. Confirm business rules and authorization with prospective operators. Benchmark the chosen persistence stack with a representative workload. Review deployment, integration and lifecycle requirements before committing to production.
"""
    for name,body in files.items():
        write(repo/"docs"/(name+".md"),f"# {name.replace('-',' ').title()} · {s.title}\n\n"+body)
    for name,diagram in diag.items():
        write(repo/"diagrams"/(name+".mmd"),diagram)

    dump(repo/"examples"/"sample-api.json",{"method":"POST","path":"/v1/"+s.endpoint,"request":s.sample,"response":response,"example":"synthetic"})
    schema_properties = {
        key: {"type": "integer" if isinstance(value, int) else "string", "example": value}
        for key,value in s.sample.items()
    }
    response_schema = {
        "type":"object","required":["id","state","version"],"properties":{
            "id":{"type":"string"},"state":{"type":"string","example":s.result},"version":{"type":"integer","minimum":1}
        }
    }
    response_content = {"application/json":{"schema":response_schema,"example":response}}
    def api_result(description, content=None):
        result={"description":description}
        if content:
            result["content"]=content
        return result
    errors = {str(code):api_result(label) for code,label in [(401,"Authentication required"),(403,"Operation forbidden"),(409,"State conflict"),(422,"Rejected input"),(429,"Throttled")]}
    route = "/v1/"+s.endpoint
    key_header={"name":"Idempotency-Key","in":"header","required":True,"schema":{"type":"string","minLength":8,"maxLength":128}}
    id_parameter={"name":"id","in":"path","required":True,"schema":{"type":"string"}}
    cursor_parameter={"name":"cursor","in":"query","required":False,"schema":{"type":"string"}}
    page_content={"application/json":{"schema":{"type":"object","required":["items"],"properties":{"items":{"type":"array","items":response_schema},"next_cursor":{"type":["string","null"]}}}}}
    dump(repo/"examples"/"openapi.json",{"openapi":"3.1.0","info":{"title":s.title+" reference API","version":"1.0.0",
          "description":"Proposed, synthetic contract. This file does not describe any deployed demo endpoint."},
        "security":[{"session":[]}],"components":{"securitySchemes":{"session":{"type":"http","scheme":"bearer"}}},
        "paths":{
            route:{"post":{"summary":"Create scoped record","parameters":[key_header],"requestBody":{"required":True,"content":{"application/json":{"schema":{"type":"object","additionalProperties":False,"required":list(s.sample),"properties":schema_properties}}}},"responses":{"201":api_result("Committed",response_content),"200":api_result("Recorded replay result",response_content),**errors}},
                   "get":{"summary":"List scoped records","parameters":[cursor_parameter],"responses":{"200":api_result("Scoped results",page_content),"401":errors["401"],"429":errors["429"]}}},
            route+"/{id}":{"get":{"summary":"Read a scoped record","parameters":[id_parameter],"responses":{"200":api_result("Scoped result",response_content),"401":errors["401"],"404":api_result("Unavailable in scope"),"429":errors["429"]}}}
        }})
    dump(repo/"examples"/"sample-data.json",{"example":"synthetic","record":{"id":"synthetic-101","entity":s.tables[0],"state":s.result},"scope":"reference"})
    write(repo/"examples"/"sample-workflow.md","# Synthetic workflow\n\n"+"\n".join(f"{i+1}. {v}" for i,v in enumerate(s.steps))+"\n\nExpected result: "+s.checks[3]+".")
    write(repo/"CONTRIBUTING.md",f"# Contributing\n\nPropose documentation changes with workflow context, sample records and evidence. Refer to [requirements](docs/requirements.md) and verify diagrams, API and test scenarios agree. Use fictional records for {s.title.lower()}.")
    write(repo/"SECURITY.md","# Security\n\nUse the relevant repository’s private vulnerability reporting channel if available. Avoid publishing credentials or real records in issues. See [defensive design](docs/security.md) for the proposed controls.")
    write(repo/"CHANGELOG.md",f"# Changelog\n\n## Portfolio edition\n\nAdded the {s.title} engineering documentation, synthetic workflow examples and editorial assets.")
    write(repo/".gitignore",".DS_Store\n.env\n.env.*\n*.local\n__pycache__/")
    write(repo/"portfolio"/"linkedin-post.md",linkedin(s))
    write(repo/"portfolio"/"github-summary.md",f"# GitHub summary\n\n{s.title} · {s.status}. {s.problem} {s.headline}\n\n{s.bengali}")
    write(repo/"portfolio"/"interview-explanation.md",f"""# Interview walkthrough

Open with the user handoff: {s.handoff}. Explain the consequence of failure using this scenario: {s.problem}

Describe how the service and datastore protect the primary write. {s.decision}

Explain the trade-off. {s.tradeoff}

Close with the acceptance criteria and the evidence boundary. {s.acceptance} {s.evidence}
""")
    write(repo/"portfolio"/"project-presentation.md",f"""# Architecture presentation

1. Introduce {s.audience.lower()} and the workflow issue. {s.problem}
2. Show the workflow: {' → '.join(s.steps)}.
3. Walk through [the component boundary](../docs/system-architecture.md) and [the data model](../docs/database-design.md).
4. Discuss the main trade-off. {s.tradeoff}
5. Demonstrate a failure scenario: {s.checks[1]}.
6. Close with the current status and [roadmap](../docs/roadmap.md).
""")
    link_line = f"[Live sample-data demo]({demos[s.slug]}) · " if s.slug in demos else ""
    link_line += f"[Portfolio hub]({base if base_confirmed else gh+'/'+hub_slug})"
    sections="""overview problem-statement requirements system-architecture database-design api-design ui-ux-design user-roles workflows security testing deployment technical-decisions roadmap limitations""".split()
    document=f"""# {s.title}

**{s.status}** · Shebayan technology

{s.problem} **{s.headline}**

{link_line}

![{s.alt}](assets/cover.png)

## Product and scope

For {s.audience.lower()}. {s.evidence}

{s.bengali}

{related_md(s)}

## Engineering decisions

- **Architecture:** {' → '.join(s.components[:3])}. {s.stack}
- **Consistency:** {s.integrity}
- **Trade-off:** {s.tradeoff}

![Reference architecture for {s.title}](assets/diagrams/architecture.png)

## Follow the workflow

{chr(10).join(f"{i+1}. {x}." for i,x in enumerate(s.steps))}

Intended outcome: {s.acceptance}

## Features and operating roles

{chr(10).join(f"- {name}" for name in s.scope)}

{s.roles}

## Data, API and security

The core model covers `{s.tables[0]}` and related records. The reference write route is `POST /v1/{s.endpoint}` with a scoped {s.actor.replace('_',' ')}. {s.decision}

## UI, test strategy and deployment

[Workflow preview](docs/ui-ux-design.md) · [Proposed acceptance matrix](docs/testing.md) · [Deployment boundary](docs/deployment.md)

## Roadmap and limitations

{s.evidence} Review prerequisites and next scope in the [roadmap](docs/roadmap.md).

## Technical documentation

{links(sections)}

## Portfolio and examples

[Examples](examples/sample-workflow.md) · [Reference OpenAPI](examples/openapi.json) · [Interview walkthrough](portfolio/interview-explanation.md) · [Architecture presentation](portfolio/project-presentation.md) · [LinkedIn post](portfolio/linkedin-post.md)

[Shebayan technology]({brand}) · [Robiul Islam]({gh})
"""
    write(repo/"README.md",document)
    write(repo/"assets"/"screenshots"/"README.md",f"# Screenshot provenance\n\n{s.evidence}\n\nThe [workflow design](../wireframes/workflow.png) uses synthetic records.")
    for f,target in [("cover-"+s.slug+".png","cover.png"),("workflow-"+s.slug+".png","wireframes/workflow.png"),("architecture-"+s.slug+".png","diagrams/architecture.png")]:
        dest=repo/"assets"/target
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(assets/f,dest)
    demo=work/"references"/(s.slug+".jpg")
    if demo.exists():
        img=Image.open(demo).convert("RGB")
        img.thumbnail((1250,900))
        img.save(repo/"assets"/"screenshots"/"published-demo.jpg", quality=86,optimize=True)
    return sections

def get_img(s,size):
    return f'assets/{size}-{s.slug}.png'

def layout(title,desc,content,prefix="",og="assets/cover-hub.png",path=""):
    metadata=""
    if base_confirmed:
        metadata=f'<link rel="canonical" href="{base+path}"><meta property="og:url" content="{base+path}"><meta property="og:image" content="{base+og}">'
    return f"""<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(title)} | Shebayan technology</title>
<meta name="description" content="{h(desc)}">
<meta property="og:type" content="website"><meta property="og:title" content="{h(title)}"><meta property="og:description" content="{h(desc)}">{metadata}
<link rel="stylesheet" href="{prefix}assets/style.css"></head>
<body><a class="skip" href="#content">Skip to content</a>
<header><div class="wrap nav"><a class="brand" href="{prefix or './'}"><span aria-hidden="true">S</span> Shebayan technology</a><nav aria-label="Main navigation"><a href="{prefix}#work">Case studies</a><a href="{gh}">GitHub ↗</a></nav></div></header>
{content}
<footer><div class="wrap footer-inner"><span>Robiul Islam · Shebayan technology</span><a href="{brand}">Company website ↗</a></div></footer></body></html>"""

def generate_site():
    cats=list(dict.fromkeys(s.category for s in studies))
    filter_buttons='<button type="button" data-category="all" aria-pressed="true">All projects</button>'+''.join(f'<button type="button" data-category="{h(c)}" aria-pressed="false">{h(c)}</button>' for c in cats)
    cards=[]
    for s in studies:
        prefix="../../"
        detail=f"studies/{s.repo}/"
        cards.append(f'<article class="card" data-category="{h(s.category)}"><img src="{("assets/demo-"+s.slug+".jpg" if s.slug in demos else get_img(s,"workflow"))}" alt="" width="1020" height="560" loading="lazy"><div class="card-copy"><span class="status">{h(s.status)}</span><h3><a href="{detail}">{h(s.title)}</a></h3><p>{h(s.problem)}</p><span class="read" aria-hidden="true">Read case study ↗</span></div></article>')
        demo=f'<a class="button secondary" href="{demos[s.slug]}">Live demo ↗</a>' if s.slug in demos else ""
        reference=f'<p><a href="{related[s.slug][0]}">{h(related[s.slug][1])} ↗</a></p>' if s.slug in related else ""
        preview = "Design concept · fictional sample records"
        image = get_img(s,"workflow")
        if s.slug in demos:
            image=f"assets/demo-{s.slug}.jpg"
            preview="Published demo screenshot · sample data"
        prev=studies[s.number-2] if s.number>1 else None
        nxt=studies[s.number] if s.number<len(studies) else None
        nav_left=f'<a href="../{prev.repo}/">← {h(prev.title)}</a>' if prev else '<a href="../../#work">← All case studies</a>'
        nav_right=f'<a href="../{nxt.repo}/">{h(nxt.title)} →</a>' if nxt else '<a href="../../#work">All case studies →</a>'
        article=f"""
<main id="content"><section class="hero detail"><div class="wrap hero-layout"><div><p class="kicker">{h(s.category)}</p><h1>{h(s.title)}</h1><p class="intro">{h(s.problem)}</p><p class="status">{h(s.status)}</p><div class="actions"><a class="button primary" href="{s.public_docs}">GitHub case study ↗</a>{demo}</div></div>
<figure class="hero-art"><img src="{prefix}{image}" alt="{h(s.view)} preview" width="1020" height="560"></figure></div></section>
<div class="wrap"><div class="article">
<nav class="jump" aria-label="In this case study"><a href="#workflow">Workflow</a><a href="#design">Engineering decisions</a><a href="#verification">Status and evidence</a></nav>
<section id="workflow"><p class="kicker">{h(s.view)}</p><h2>{h(s.headline)}</h2><p>Designed for {h(s.audience.lower())}.</p><ol class="steps">{''.join(f'<li>{h(step)}</li>' for step in s.steps)}</ol>
<figure><img class="chart" src="{prefix}{image}" alt="{h(s.view)} and {h(s.panel.lower())}" loading="lazy"><figcaption>{preview}</figcaption></figure></section>
<section id="design"><h2>Engineering decisions</h2><p>{h(s.decision)}</p><div class="panel"><h3>Architecture</h3><p>{h(s.stack)}</p><figure><img src="{prefix}{get_img(s,"architecture")}" alt="{h(s.components[0])} calls {h(s.components[1])}, which uses {h(s.components[2])} and {h(s.components[3])}." loading="lazy"><figcaption>Reference component diagram</figcaption></figure></div><div class="panel"><h3>Trade-off</h3><p>{h(s.tradeoff)}</p></div></section>
<section id="verification"><h2>Status and evidence</h2><p>{h(s.evidence)}</p>{reference}<p><strong>Acceptance goal.</strong> {h(s.acceptance)}</p><p class="bn" lang="bn">{h(s.bengali)}</p></section>
<nav class="next" aria-label="Adjacent case studies">{nav_left}{nav_right}</nav></div></div></main>"""
        write(study_root/s.repo/"index.html",layout(s.title,s.problem,article,prefix,get_img(s,"cover"),detail))
    landing=f"""
<main id="content"><section class="hero"><div class="wrap hero-layout"><div><p class="kicker">Engineering portfolio</p><h1>Software engineering case studies</h1><p class="intro">Robiul Islam explores how business software handles real workflows, from checkout and inventory to approvals and learning.</p><div class="actions"><a class="button primary" href="#work">Explore the 14 case studies ↓</a><a class="button secondary" href="{gh}/{hub_slug}">Browse GitHub ↗</a></div></div>
<div class="hero-art hero-panels" aria-label="Featured case studies"><a href="studies/shebayan-erp-pos-case-study/"><img src="assets/demo-erp-pos.jpg" alt=""><span>ERP / POS ↗</span></a><a href="studies/shebayan-ecommerce-case-study/"><img src="assets/demo-ecommerce.jpg" alt=""><span>E-Commerce ↗</span></a><a href="studies/shebayan-mobile-app-case-study/"><img src="assets/workflow-mobile-app.png" alt=""><span>Mobile Apps ↗</span></a><a href="studies/shebayan-lms-case-study/"><img src="assets/workflow-lms.png" alt=""><span>Learning Platforms ↗</span></a></div></div></section>
<section class="collection wrap" id="work"><div class="section-head"><h2>Case studies</h2><p data-count aria-live="polite">14 case studies</p></div>
<div class="filters" hidden role="group" aria-label="Filter case studies">{filter_buttons}</div>
<div class="grid">{''.join(cards)}</div></section>
<section class="about"><div class="wrap"><h2>About the portfolio</h2><p>Shebayan technology is a software development initiative led by Robiul Islam in Bangladesh. The collection shows how a product workflow becomes a technical design, with scope and evidence visible on each page.</p></div></section></main><script src="assets/filter.js" defer></script>"""
    write(site/"index.html",layout("Software engineering case studies","Fourteen public engineering case studies by Robiul Islam and Shebayan technology.",landing))
    write(site/".nojekyll","")
    if base_confirmed:
        write(site/"sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"\n".join(f"  <url><loc>{url}</loc></url>" for url in [base]+[p.url for p in studies])+"\n</urlset>")
    for name in ["style.css","filter.js"]:
        shutil.copyfile(work/name,assets/name)

def write_hub():
    table="\n".join(f"| [{s.title}]({s.public_docs}) | {s.category} | {s.status} | {f'[Read study]({s.url})' if base_confirmed else f'[Page source](docs/studies/{s.repo}/index.html)'} |" for s in studies)
    write(hub/"README.md",f"""# Shebayan technology · Software engineering portfolio

Fourteen software engineering case studies by Robiul Islam, covering retail, commerce, service operations, digital platforms and learning.

{f'[Open the public portfolio]({base}) · ' if base_confirmed else ''}[Company website]({brand}) · [LinkedIn Featured kit](portfolio/FEATURED.md)

![Software engineering portfolio cover](docs/assets/cover-hub.png)

| Case study repository | Category | Product evidence | Portfolio page |
| --- | --- | --- | --- |
{table}

The ERP/POS and e-commerce entries link to existing sample-data demos. Each other entry is a proposed architecture, with a related public software example where applicable.

## Work with the collection

- [Publishing and local preview](PUBLISHING.md)
- [Bilingual launch post and Featured entries](portfolio/FEATURED.md)
- [Audit and implementation evidence](AUDIT.md)
- [Editorial source](source/README.md)
""")
    rows=[["Software Engineering Portfolio","Fourteen studies across commerce, operations, service workflows and learning.",base if base_confirmed else gh+"/"+hub_slug,gh+"/"+hub_slug,"docs/assets/cover-hub.png","Preview of four portfolio categories.","Portfolio hub"]]
    rows += [[s.title,f"{s.problem} {s.headline}",s.url if base_confirmed else s.public_docs,s.public_docs,"docs/assets/cover-"+s.slug+".png",s.alt,s.status] for s in studies]
    manifest=hub/"portfolio"/"featured.csv"
    manifest.parent.mkdir(parents=True,exist_ok=True)
    with manifest.open("w",encoding="utf-8-sig",newline="") as f:
        csv.writer(f).writerows([["title","description","currently intended destination","repository","cover","alt text","status"]]+rows)
    li=[]
    for index,(title,desc,dest,_,cover_path,alt,status) in enumerate(rows):
        li.append(f"""## {title}

**Description**  
{desc}

**Destination**  
{dest}

**Cover**  
[{title} PNG](../{cover_path})

**Alt text**  
{alt}

**Status**  
{status}
""")
    launch=base if base_confirmed else gh+"/"+hub_slug
    write(hub/"portfolio"/"FEATURED.md",f"""# LinkedIn Featured

Start with the full collection. ERP/POS and E-Commerce are evidence-backed highlights. Add the mobile architecture study to show a distinct engineering concern, offline synchronization.

## Launch post · English

What should happen when two cashiers try to sell the same last unit? How do you tell whether a mobile update reached the server after an offline edit?

I’m sharing 14 software engineering case studies through Shebayan technology. Each follows one workflow through its design decisions, data model and acceptance criteria. The ERP/POS and e-commerce entries include public sample-data demos. The other entries are architecture studies.

Explore the collection  
{launch}

## উদ্বোধনী পোস্ট · বাংলা

দুই ক্যাশিয়ার একই সময়ে শেষ পণ্যটি বিক্রি করতে চাইলে কী হবে? ইন্টারনেট ছাড়া অ্যাপে দেওয়া পরিবর্তনটি পরে সার্ভারে পৌঁছেছে কি না, ব্যবহারকারী কীভাবে বুঝবেন?

Shebayan technology-এর ১৪টি সফটওয়্যার ইঞ্জিনিয়ারিং কেস স্টাডিতে এমন প্রশ্ন ধরে ওয়ার্কফ্লো, ডেটা মডেল ও যাচাইয়ের মানদণ্ড দেখিয়েছি। ERP/POS ও ই-কমার্সের নমুনা ডেমো আছে। অন্যগুলো আর্কিটেকচার স্টাডি।

সব কেস স্টাডি দেখুন  
{launch}

"""+"\n".join(li))
    write(hub/"PUBLISHING.md",f"""# Publish and preview

## Local preview

From the hub directory, run `python3 -m http.server 8000 --directory docs` and open `http://localhost:8000/`.

## GitHub Pages

Use [GitHub’s publishing-source instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Set the hub Pages source to `main` and `/docs`. After a successful deployment, use the real published URL to confirm canonical and Open Graph metadata and generate the sitemap. The source generator has a `--published` option for the standard project URL when confirmed.

## LinkedIn

Publish the verified hub or project URL as a link in the individual profile’s Featured section. Use the prepared title, description and cover in [FEATURED.md](portfolio/FEATURED.md). Review the displayed preview before saving. See [LinkedIn’s Featured FAQ](https://www.linkedin.com/help/linkedin/answer/a552452/featured-section-on-your-profile-faqs).
""")
    write(hub/"source"/"README.md","# Editorial source\n\nThe study, workflow, schema and design data drive the public UI previews and documentation. The source is supplied with the portfolio package and uses Python 3, Pillow, Graphviz and DejaVu fonts. Run `python3 source/generate.py` from the hub to regenerate the site and sibling case-study repositories. `docs/` contains the built website.")
    for name in ["studies.txt","details.txt","schema.txt","transitions.txt","scope.json","generate.py","style.css","filter.js"]:
        target=hub/"source"/name
        if (work/name).resolve()!=target.resolve():
            shutil.copyfile(work/name,target)
    for slug in demos:
        source=work/"references"/(slug+".jpg")
        target=hub/"source/references"/(slug+".jpg")
        target.parent.mkdir(parents=True,exist_ok=True)
        if source.exists() and source.resolve()!=target.resolve():
            shutil.copyfile(source,target)

def main():
    assets.mkdir(parents=True,exist_ok=True)
    for s in studies:
        workflow_image(s,assets/("workflow-"+s.slug+".png"))
        cover(s,assets/("cover-"+s.slug+".png"))
        dot=diagram_png(s,assets/("architecture-"+s.slug+".png"))
        write(hub/"source"/"diagrams"/(s.slug+".dot"),dot)
        generate_repo(s)
        img=out/s.repo/"assets"/"screenshots"/"published-demo.jpg"
        if img.exists():
            shutil.copyfile(img,assets/("demo-"+s.slug+".jpg"))
    for s in studies:
        if s.slug in hub_fallback:
            shutil.copytree(out/s.repo,hub/"case-studies"/s.repo,dirs_exist_ok=True)
    cover(None,assets/"cover-hub.png")
    generate_site()
    write_hub()
    print(f"Built {len(studies)} studies and the portfolio hub at {out}")

if __name__=="__main__":
    main()
