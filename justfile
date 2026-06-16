
push:
    mkdir -p ~/.claude/skills/annascaul
    cp src/SKILL.md src/tom.py src/tom.toml ~/.claude/skills/annascaul/

pull:
    cp ~/.claude/skills/annascaul/SKILL.md src/
    cp ~/.claude/skills/annascaul/tom.py src/
    cp ~/.claude/skills/annascaul/tom.toml src/
