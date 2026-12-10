#!/usr/bin/env python3
"""Compara as skills disponíveis na sessão com as citadas em references/catalog.md.

Uso:
  1. Salve a lista de skills da sessão num arquivo de texto (uma por linha, ou a
     lista colada como está: o script extrai tudo que parece "plugin:skill").
     Use a lista COMPLETA: com lista parcial, a seção "ausentes" sai inflada.
  2. python3 catalog_diff.py skills_atuais.txt [caminho/do/catalog.md]

Saída: plugins/skills novos (não citados no catálogo) e citações do catálogo que
não existem mais. Só lê arquivos; não altera nada.
"""
import re
import sys
from pathlib import Path

TOKEN = re.compile(r"\b([a-z0-9][a-z0-9-]*):([a-z0-9][a-z0-9:_-]*)")


def tokens(text):
    found = set()
    for plugin, skill in TOKEN.findall(text):
        skill = skill.rstrip(":-")
        if plugin in {"http", "https", "c", "notion"} or not skill:
            continue
        found.add(f"{plugin}:{skill}")
    return found


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    current_text = Path(sys.argv[1]).read_text(encoding="utf-8")
    catalog_path = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / "references" / "catalog.md"
    catalog_text = catalog_path.read_text(encoding="utf-8")

    current = tokens(current_text)
    cited = tokens(catalog_text)
    current_plugins = {t.split(":")[0] for t in current}
    # plugins citados também por nome solto (ex.: "video-shotcraft", "watch-video")
    cited_plugins = {t.split(":")[0] for t in cited} | {
        p for p in current_plugins if re.search(rf"(?<![\w-]){re.escape(p)}(?![\w-])", catalog_text)
    }

    new_plugins = sorted(current_plugins - cited_plugins)
    # plugin citado só pelo nome ou com "plugin:*" cobre todas as suas skills
    explicit = {t.split(":")[0] for t in cited}
    wildcard = set(re.findall(r"\b([a-z0-9][a-z0-9-]*):\*", catalog_text)) | (cited_plugins - explicit)
    new_skills = sorted(
        t for t in current - cited if t.split(":")[0] in cited_plugins and t.split(":")[0] not in wildcard
    )
    # skills citadas cujo plugin está na sessão mas a skill sumiu
    gone = sorted(t for t in cited - current if t.split(":")[0] in current_plugins and "*" not in t and "<" not in t)
    gone_plugins = sorted({t.split(":")[0] for t in cited} - current_plugins)

    def show(title, items):
        print(f"\n## {title} ({len(items)})")
        for i in items:
            print(f"- {i}")

    show("Plugins novos (fora do catálogo)", new_plugins)
    show("Skills novas de plugins já catalogados", new_skills)
    show("Citadas no catálogo mas ausentes nesta sessão", gone)
    show("Plugins do catálogo ausentes nesta sessão", gone_plugins)


if __name__ == "__main__":
    main()
