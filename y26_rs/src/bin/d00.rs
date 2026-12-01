use anyhow::Result;
use y26_rs::input;


fn part_a(inp: &str) -> String {
    return "".to_owned();
}

fn part_b(inp: &str) -> String {
    return "".to_owned();
}

fn main() -> Result<()>{
    let inp = std::env::args().nth(1).unwrap_or("d00.in".to_owned());
    let inp = input(&inp)?;
    println!("A: {}", part_a(&inp.trim()));
    println!("B: {}", part_b(&inp.trim()));
    Ok(())
}
