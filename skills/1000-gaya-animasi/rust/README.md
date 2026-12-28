# CLI Rust gaya-animasi

Membaca katalog JSON skill 1000-gaya-animasi tanpa dependensi eksternal.

Build dan jalankan (butuh toolchain Rust/cargo):

```bash
cd rust
cargo build --release
./target/release/gaya-animasi validasi
./target/release/gaya-animasi cari panel-teknis
./target/release/gaya-animasi detail gaya-0002
./target/release/gaya-animasi daftar 5
```

Atau satu file tanpa cargo: `rustc -O src/main.rs -o gaya-animasi`

Katalog dicari di `../assets/katalog-1000-gaya.json` relatif dari folder rust,
atau beri path lewat argumen `--katalog <path>`.
