#!/usr/bin/env python3
"""Valida estrutura e instalador usando somente a biblioteca padrão."""
from pathlib import Path
import os, re, shutil, subprocess, sys, tempfile
ROOT = Path(__file__).resolve().parents[1]
errors = []
def check(ok, message):
    print(("PASS" if ok else "FAIL") + " — " + message)
    if not ok: errors.append(message)
def read(p): return p.read_text(encoding="utf-8")

required = ["CLAUDE.md", "README.md", "LICENSE", "logo.svg", "install.sh", "CHANGELOG.md", "CONTRIBUTING.md", "docs/auditoria-v1.md", "docs/arquitetura.md", "docs/compatibilidade.md", "docs/roadmap.md", "docs/indice.md", "docs/guias/instalacao.md", "docs/benchmarks/README.md", ".claude/core/rules/gerais.md", ".claude/core/standards/engenharia.md", ".claude/core/quality-gates/quality-gate.md", ".claude/core/templates/adr.md", ".claude/core/templates/contexto-projeto.md", ".claude/core/templates/relatorio-entrega.md", ".claude/core/decisions/ADR-0001-core-modular.md"]
check(all((ROOT / x).is_file() for x in required), "arquivos obrigatórios e documentação mínima")
agent_files = sorted((ROOT / ".claude/agents").glob("*.md"))
agent_names=[]
for p in agent_files:
    s=read(p); fm=re.match(r"\A---\n(.*?)\n---\n",s,re.S)
    check(bool(fm), f"frontmatter de agent {p.name}")
    if fm:
        name=re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$",fm.group(1)); desc=re.search(r"(?m)^description:\s*.+$",fm.group(1))
        check(bool(name and desc), f"name/description válidos em {p.name}")
        if name: agent_names.append(name.group(1))
check(len(agent_files)==31, "31 agents presentes")
check(all(len(read(p).splitlines()) >= 18 for p in agent_files), "agents têm método e limites além do frontmatter")
check(len(agent_names)==len(set(agent_names)), "nomes de agents sem duplicação")
expected={"qa-engineer","database-architect","devops-engineer","performance-engineer","quality-gate"}
check(expected.issubset(set(agent_names)), "cinco novos agents do inventário")

# Ferramentas por papel: allowlist explícita em todo agent; quem revisa, avalia
# segurança ou emite veredito é somente leitura por construção. Bash conta como
# escrita (altera arquivos via shell), então também fica fora desses papéis.
KNOWN_TOOLS={"Read","Grep","Glob","Edit","Write","Bash","WebSearch","WebFetch","NotebookEdit"}
WRITE_TOOLS={"Edit","Write","Bash","NotebookEdit"}
READ_ONLY_AGENTS={"accessibility-specialist","analista-negocios","arquiteto-software","cloud-architect","designer-interface-premium","engenheiro-produto","especialista-seguranca","growth-analyst","performance-engineer","privacy-lgpd-specialist","product-manager","quality-gate","release-manager","revisor-codigo","ux-researcher"}
agent_tools={}
for p in agent_files:
    fm=re.match(r"\A---\n(.*?)\n---\n",read(p),re.S)
    tools_line=re.search(r"(?m)^tools:\s*(.+)$",fm.group(1)) if fm else None
    tools=[t.strip() for t in tools_line.group(1).split(",")] if tools_line else []
    agent_tools[p.stem]=tools
    check(bool(tools) and all(t in KNOWN_TOOLS for t in tools), f"tools declaradas e conhecidas em {p.name}")
    check("Read" in tools, f"agent {p.name} lê o contexto antes de agir")
check(all(not (WRITE_TOOLS & set(agent_tools[name])) for name in READ_ONLY_AGENTS), "agents de revisão/segurança/qualidade sem ferramenta de escrita")
check(all(name in agent_tools for name in READ_ONLY_AGENTS), "inventário de agents somente leitura confere com os arquivos")

skill_dirs=sorted(p for p in (ROOT/".claude/skills").iterdir() if p.is_dir())
check(len(skill_dirs)==32, "32 skills presentes")
orch=read(ROOT/".claude/core/orchestration/orquestracao.md") if (ROOT/".claude/core/orchestration/orquestracao.md").exists() else ""
check(all(x in orch for x in ["só planeja","contexto limpo","Contrato de relatório","replanej","portão de autorização"]), "padrão de orquestração presente no Core")
check((ROOT/".claude/core/templates/brief-delegacao.md").exists(), "template de brief de delegação presente")
section_names=["Objetivo","Quando utilizar","Contexto necessário","Processo de execução","Regras obrigatórias","Casos extremos","Critérios de qualidade","Exemplos práticos","Formato de entrega","Erros a evitar"]
for d in skill_dirs:
    p=d/"SKILL.md"; s=read(p) if p.is_file() else ""
    fm=re.match(r"\A---\n(.*?)\n---\n",s,re.S)
    check(bool(fm), f"frontmatter skill {d.name}")
    if fm:
        n=re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$",fm.group(1)); desc=re.search(r"(?m)^description:\s*.+$",fm.group(1))
        check(bool(n and desc and n.group(1)==d.name), f"frontmatter/nome consistente {d.name}")
    heads=re.findall(r"(?m)^##\s+(\d+)\.\s+(.+?)\s*$",s)
    check(heads==[(str(i),name) for i,name in enumerate(section_names,1)], f"10 seções ordenadas {d.name}")
    if heads:
        bodies = re.split(r"(?m)^##\s+\d+\.\s+.+?\s*$", s)[1:]
        check(len(s.splitlines()) >= 40 and all(len(re.sub(r"[`*_#|>-]", "", body).strip()) >= 75 for body in bodies), f"seções com conteúdo operacional {d.name}")

all_md=[p for p in ROOT.rglob("*.md") if ".git" not in p.parts]
link_re=re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
link_errors=[]
for p in all_md:
    for raw in link_re.findall(read(p)):
        link=raw.split("#",1)[0].split("?",1)[0]
        if not link or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:",link): continue
        target=(p.parent/link).resolve()
        if not target.exists(): link_errors.append(f"{p.relative_to(ROOT)} -> {raw}")
check(not link_errors, "links internos relativos apontam para arquivos existentes" + (": " + ", ".join(link_errors) if link_errors else ""))
check(all(x in read(ROOT/".claude/core/quality-gates/quality-gate.md") for x in ["**PASS**", "**PASS WITH WARNINGS**", "**FAIL**", "**NOT VERIFIED**"]), "vereditos de Quality Gate documentados")
check(all(x in read(ROOT/".claude/skills/auditoria-seguranca-web/SKILL.md") for x in ["Critical","High","Medium","Low","Informational","SSRF","CSRF","RLS"]), "superfície e matriz de segurança presentes")
gate = read(ROOT/".claude/core/quality-gates/quality-gate.md")
check(all(x in gate for x in ["baixo", "médio", "alto", "Evidência aceitável", "Risco residual"]), "gate cobre risco proporcional, evidência e formato do veredito")
check(all(x in read(ROOT/"README.md") for x in ["analista-negocios", "database-architect", "quality-gate", "analise-financeira-honesta", "auditoria-seguranca-web", "revisao-pr", "não há adaptadores"]), "README inclui exemplos e limites de agentes/skills")

# Evita reintrodução dos identificadores pessoais sinalizados; a URL oficial do clone é permitida.
personal = []
for p in [x for x in ROOT.rglob("*") if x.is_file() and ".git" not in x.parts and x.suffix in {".md", ".py", ".sh", ".svg"}]:
    for n, line in enumerate(read(p).splitlines(), 1):
        if re.search(r"C[o]sta|Gabriel|rosto", line, re.I) and "https://github.com/vazmakson-ops/claude-forge-kit.git" not in line:
            personal.append(f"{p.relative_to(ROOT)}:{n}")
check(not personal, "busca de identificadores pessoais sem ocorrências")

with tempfile.TemporaryDirectory(prefix="forge-kit-test-") as td:
    dest=Path(td)/"project"
    def run(*args): return subprocess.run([str(ROOT/"install.sh"),*map(str,args),str(dest)],capture_output=True,text=True)
    first=run(); check(first.returncode==0 and (dest/".claude/core/rules/gerais.md").is_file(), "instala em destino temporário")
    second=run(); check(second.returncode==0 and "ignorados=" in second.stdout and "atualizados=0" in second.stdout, "reinstalação idempotente")
    victim=dest/".claude/skills/revisao-pr/SKILL.md"; victim.write_text("conteúdo local\n",encoding="utf-8")
    conflict=run(); backups=list((dest/".forge-kit-backups").rglob("SKILL.md"))
    check(conflict.returncode==0 and victim.read_text(encoding="utf-8")=="conteúdo local\n" and bool(backups), "conflito preservado com backup")
    update=run("--update"); backups=list((dest/".forge-kit-backups").rglob("SKILL.md"))
    check(update.returncode==0 and victim.read_text(encoding="utf-8")==read(ROOT/".claude/skills/revisao-pr/SKILL.md") and len(backups)>=2, "atualização explícita faz backup e aplica pacote")
    before=victim.read_bytes(); dry=run("--dry-run"); check(dry.returncode==0 and "DRY-RUN" in dry.stdout and victim.read_bytes()==before, "dry-run não altera arquivos")


print(f"\nResultado: {len(errors)} falha(s).")
sys.exit(1 if errors else 0)
