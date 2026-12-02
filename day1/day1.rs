use std::collections::HashMap;
use std::fs;

pub fn load(file: &str) -> Result<Vec<i32>, Box<dyn std::error::Error>> {
    let text = fs::read_to_string(file)?;
    let values = text
        .lines()
        .map(str::trim)
        .filter(|line| !line.is_empty())
        .map(|line| line.parse::<i32>())
        .collect::<Result<Vec<i32>, _>>()?;
    Ok(values)
}

pub fn first_three_product(values: &[i32], highest: bool) -> i64 {
    let mut frequencies: HashMap<i32, usize> = HashMap::new();

    for value in values {
        *frequencies.entry(*value).or_insert(0) += 1;
    }

    let mut sorted_frequencies: Vec<(i32, usize)> = frequencies.into_iter().collect();
    sorted_frequencies.sort_by(|a, b| {
        if highest {
            b.1.cmp(&a.1)
        } else {
            a.1.cmp(&b.1)
        }
    });

    sorted_frequencies
        .iter()
        .take(3)
        .map(|&(value, _)| i64::from(value))
        .product()
}

pub fn part1(values: &[i32]) -> i64 {
    first_three_product(values, true)
}

pub fn part2(values: &[i32]) -> i64 {
    first_three_product(values, false)
}

fn check_examples() -> Result<(), Box<dyn std::error::Error>> {
    let values = load("test1.txt")?;
    assert_eq!(part1(&values), 186276, "part1(load('test1.txt'))");
    assert_eq!(part2(&values), 193050, "part2(load('test1.txt'))");
    println!("examples: test1.txt -> 186276 / 193050 ok");
    Ok(())
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    check_examples()?;

    let values = load("input1.txt")?;
    let value = part1(&values);
    println!("Part 1: {value}");

    let value = part2(&values);
    println!("Part 2: {value}");

    Ok(())
}
