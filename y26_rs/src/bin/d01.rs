use anyhow::Result;
use y26_rs::input;
use std::collections::HashMap;

fn part_a(inp: &str) -> String {
    let nums = inp.split("\n")
        .map(|line| line.parse::<u32>().expect("Bad number!"));
    let mut count = HashMap::new();
    for num in nums {
        count.entry(num).and_modify(|num| *num += 1).or_insert(1u32);
    }
    let mut count = count.into_iter().collect::<Vec<(u32, u32)>>();
    count.sort_by_key(|(_, v)| *v);
    let iter = count.iter().rev();

    return iter.take(3).map(|(k, _)| *k as u64).product::<u64>().to_string()
}

fn part_b(inp: &str) -> String {
    let nums = inp.split("\n")
        .map(|line| line.parse::<u32>().expect("Bad number!"));
    let mut count = HashMap::new();
    for num in nums {
        count.entry(num).and_modify(|num| *num += 1).or_insert(1u32);
    }
    let mut count = count.into_iter().collect::<Vec<(u32, u32)>>();
    count.sort_by_key(|(_, v)| *v);
    let iter = count.iter();

    return iter.take(3).map(|(k, _)| *k as u64).product::<u64>().to_string()
}

fn main() -> Result<()>{
    let inp = std::env::args().nth(1).unwrap_or("d01.in".to_owned());
    let inp = input(&inp)?;
    println!("A: {}", part_a(&inp.trim()));
    println!("B: {}", part_b(&inp.trim()));
    Ok(())
}
