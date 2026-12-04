use std::fs;

const COLORS: [u8; 6] = *b"roygbv";
const NUM_COLORS: u64 = COLORS.len() as u64;

fn build_lookup() -> [u8; 256] {
    let mut table = [0u8; 256];
    for (i, c) in COLORS.iter().enumerate() {
        table[*c as usize] = i as u8;
    }
    table
}

/// Read the program from `path`, or from stdin when `path` is `None`.
fn load(path: &str) -> Result<Vec<u8>, String> {
    let source =
        fs::read_to_string(path).map_err(|error| format!("cannot read {}: {error}", path))?;
    compile_program(source.trim())
}

fn compile_program(source: &str) -> Result<Vec<u8>, String> {
    if !source.bytes().all(|byte| COLORS.contains(&byte)) {
        return Err("Invalid color(s) present, must be one of r,o,y,g,b,v".to_string());
    }

    let lookup: [u8; 256] = build_lookup();

    Ok(source.bytes().map(|byte| lookup[byte as usize]).collect())
}

fn distance(program: &[u8]) -> u64 {
    let mut last = 0u8;
    let mut wraps = 0u64;

    for &instruction in program {
        if instruction <= last {
            wraps += 1;
        }
        last = instruction;
    }

    wraps * NUM_COLORS + u64::from(last)
}

fn optimize(program: &[u8]) -> Vec<u8> {
    let mut optimized: Vec<u8> = program.iter().copied().filter(|&i| i == 0).collect();
    let mut rest: Vec<u8> = program.iter().copied().filter(|&i| i != 0).collect();

    rest.sort_unstable_by(|a, b| b.cmp(a));
    optimized.extend_from_slice(&rest);

    optimized
}

fn part1(program: &[u8]) -> u64 {
    distance(program)
}

fn part2(program: &[u8]) -> u64 {
    distance(&optimize(program))
}

fn main() -> Result<(), String> {
    let program = load("input1.txt")?;

    println!("Part 1: {}", part1(&program));
    println!("Part 2: {}", part2(&program));

    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    fn program(source: &str) -> Vec<u8> {
        compile_program(source).expect("valid program")
    }

    #[test]
    fn part1_matches_problem_examples() {
        assert_eq!(part1(&program("obbvb")), 16);
        assert_eq!(part1(&program("roygbv")), 11);
        assert_eq!(part1(&program("vbgyor")), 30);
        assert_eq!(part1(&program("vvvvvv")), 35);
    }

    #[test]
    fn part2_matches_problem_examples() {
        assert_eq!(part2(&program("rybryb")), 32);
        assert_eq!(part2(&program("vrvbvg")), 33);
        assert_eq!(part2(&program("groovyyoyo")), 55);
        assert_eq!(part2(&program("roygbvroygbvroygbv")), 103);
    }
}
