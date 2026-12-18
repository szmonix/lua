use mlua::Lua;

fn main() {
    let lua = Lua::new();
    lua.load(
        include_str!("../../script.lua") //change it
    ).exec().unwrap();
}
