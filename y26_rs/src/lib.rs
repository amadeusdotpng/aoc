use anyhow::{Context, Result};

pub fn input(filename: &str) -> Result<String> {
    let path = "inp/".to_owned() + filename;
    std::fs::read_to_string(&path)
        .with_context(|| format!("Failed to read {}!", &path))
}
