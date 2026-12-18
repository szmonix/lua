dofile(
    (debug.getinfo(1, "S").source:match("^@?(.*[/\\])") or "./") .. "../script.lua" --change it
)