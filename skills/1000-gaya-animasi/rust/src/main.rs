//! CLI katalog 1000 gaya animasi — tanpa dependensi eksternal.
//! Perintah: validasi | cari <kata> | detail <id> | daftar [n]
//! Katalog: --katalog <path> atau ../assets/katalog-1000-gaya.json

use std::collections::HashSet;
use std::env;
use std::fs;
use std::process::exit;

/// Ambil semua nilai string untuk kunci JSON tertentu, urut kemunculan.
/// Cukup untuk katalog yang digenerate script Python skill ini.
fn values_for_key(json: &str, key: &str) -> Vec<String> {
    let pat = format!("\"{}\":", key);
    let mut out = Vec::new();
    let mut rest = json;
    while let Some(pos) = rest.find(&pat) {
        let after = &rest[pos + pat.len()..];
        let after = after.trim_start();
        if let Some(stripped) = after.strip_prefix('"') {
            let mut val = String::new();
            let mut chars = stripped.chars();
            while let Some(c) = chars.next() {
                match c {
                    '\\' => {
                        if let Some(n) = chars.next() {
                            val.push(match n {
                                'n' => '\n',
                                't' => '\t',
                                other => other,
                            });
                        }
                    }
                    '"' => break,
                    other => val.push(other),
                }
            }
            out.push(val);
            rest = after;
        } else {
            rest = after;
        }
    }
    out
}

/// Pecah katalog menjadi blok objek gaya berdasarkan penanda "id".
fn blocks(json: &str) -> Vec<String> {
    let mut out = Vec::new();
    let mut rest = json;
    while let Some(pos) = rest.find("\"id\":") {
        let start = rest[..pos].rfind('{').unwrap_or(pos);
        let tail = &rest[start..];
        // blok berakhir di penanda id berikutnya atau akhir array
        let end = tail[1..]
            .find("\"id\":")
            .map(|p| tail[..p + 1].rfind('{').unwrap_or(p + 1))
            .unwrap_or(tail.len());
        out.push(tail[..end].to_string());
        rest = &tail[end..];
        if rest.trim().len() <= 2 {
            break;
        }
    }
    out
}

fn first_value(block: &str, key: &str) -> String {
    values_for_key(block, key)
        .into_iter()
        .next()
        .unwrap_or_default()
}

fn main() {
    let args: Vec<String> = env::args().collect();
    let mut catalog = "../assets/katalog-1000-gaya.json".to_string();
    let mut cmd: Vec<String> = Vec::new();
    let mut i = 1;
    while i < args.len() {
        if args[i] == "--katalog" && i + 1 < args.len() {
            catalog = args[i + 1].clone();
            i += 2;
        } else {
            cmd.push(args[i].clone());
            i += 1;
        }
    }
    let json = fs::read_to_string(&catalog).unwrap_or_else(|e| {
        eprintln!("gagal membaca katalog {}: {}", catalog, e);
        exit(1);
    });
    let styles = blocks(&json);
    let action = cmd.first().map(|s| s.as_str()).unwrap_or("validasi");

    match action {
        "validasi" => {
            let ids: HashSet<String> = styles.iter().map(|b| first_value(b, "id")).collect();
            let names: HashSet<String> =
                styles.iter().map(|b| first_value(b, "nama")).collect();
            println!(
                "total gaya: {} | id unik: {} | nama unik: {}",
                styles.len(),
                ids.len(),
                names.len()
            );
            if styles.len() == 1000 && ids.len() == 1000 && names.len() == 1000 {
                println!("VALID: katalog tepat 1000 gaya unik");
            } else {
                println!("GAGAL: katalog bukan tepat 1000 gaya unik");
                exit(1);
            }
        }
        "cari" => {
            let q = cmd.get(1).map(|s| s.to_lowercase()).unwrap_or_default();
            let hits: Vec<&String> = styles
                .iter()
                .filter(|b| b.to_lowercase().contains(&q))
                .collect();
            println!("ditemukan {} gaya untuk '{}'", hits.len(), q);
            for b in hits.iter().take(10) {
                println!(
                    "{} | {} | {}",
                    first_value(b, "id"),
                    first_value(b, "nama"),
                    first_value(b, "keluarga")
                );
            }
        }
        "detail" => {
            let id = cmd.get(1).cloned().unwrap_or_default();
            match styles.iter().find(|b| first_value(b, "id") == id) {
                Some(b) => {
                    for key in [
                        "id",
                        "nama",
                        "keluarga",
                        "deskripsi",
                        "font",
                        "gerakan_masuk",
                        "transisi",
                        "gaya_caption",
                        "cocok_untuk",
                    ] {
                        println!("{}: {}", key, first_value(b, key));
                    }
                    let palet = values_for_key(b, "nama")
                        .into_iter()
                        .nth(1)
                        .unwrap_or_default();
                    println!("palet: {}", palet);
                }
                None => {
                    println!("gaya {} tidak ditemukan", id);
                    exit(1);
                }
            }
        }
        "daftar" => {
            let n: usize = cmd.get(1).and_then(|s| s.parse().ok()).unwrap_or(10);
            for b in styles.iter().take(n) {
                println!(
                    "{} | {} | cocok: {}",
                    first_value(b, "id"),
                    first_value(b, "nama"),
                    first_value(b, "cocok_untuk")
                );
            }
        }
        other => {
            eprintln!("perintah tidak dikenal: {}", other);
            eprintln!("pakai: validasi | cari <kata> | detail <id> | daftar [n]");
            exit(2);
        }
    }
}
