<div align="center">

<img src="./assets/board-header.svg" width="100%" alt="Papan sirkuit bertuliskan Jhons Janner Samuel Simatupang. Daya mengalir nirkabel dari kumparan TX ke RX dan menyalakan LED." />

<a href="https://porto-folio-weld.vercel.app/"><img src="./assets/link-portfolio.svg" height="50" alt="Portfolio" /></a>
<a href="https://linkedin.com/in/jhons-janner-samuel-s"><img src="./assets/link-linkedin.svg" height="50" alt="LinkedIn" /></a>
<a href="https://instagram.com/Jhons_Smtpg"><img src="./assets/link-instagram.svg" height="50" alt="Instagram" /></a>

</div>

Halo, saya **Jhons**, mahasiswa Teknik Komputer di Fakultas Ilmu Komputer, Universitas Brawijaya. Saya suka bagian ketika kode mulai menggerakkan sesuatu yang nyata: motor berputar, sensor membaca, LED menyala tanpa kabel.

Sehari-hari saya asisten di Laboratorium Robotika & Embedded System dan meneliti transfer daya nirkabel. Tujuan saya menjadi **Embedded & IoT Engineer**.

## Proyek yang bisa dibuka

Klik kartunya untuk masuk ke repo.

<div align="center">

<a href="https://github.com/JhonsJSSimatupang/Realtime-ROS2-Autonomous-Vehicle-Safety"><img src="./assets/card-ros2.svg" width="400" alt="Kendaraan otonom: menghindari tabrakan secara real-time dengan ROS 2 dan Simulink, diuji di simulator CARLA" /></a>
<a href="https://github.com/JhonsJSSimatupang/Solar-Tracker-Control-Simulation"><img src="./assets/card-solar.svg" width="400" alt="Solar tracker dua sumbu dengan kontrol PID: energi 32 persen lebih tinggi dari panel tetap di simulasi" /></a>
<a href="https://github.com/JhonsJSSimatupang/Optimal-Data-Center-Cooling"><img src="./assets/card-cooling.svg" width="400" alt="Pendingin data center: Nonlinear MPC memangkas listrik pendinginan 35 persen di simulasi, proyek tim" /></a>
<a href="https://github.com/JhonsJSSimatupang/Optimizing-Antenna-Performance-in-an-Indoor-Propagation-Environment"><img src="./assets/card-antenna.svg" width="400" alt="Antena dalam ruangan: mencari posisi antena dengan daya pancar paling kecil memakai ray tracing, proyek tim" /></a>
<a href="https://github.com/JhonsJSSimatupang/Project-Sistem-Digital-Lanjut---Snake-Game-VHDL-FPGA-Basys-3"><img src="./assets/card-snake.svg" width="400" alt="Snake di FPGA: game Snake dalam VHDL di Basys 3 dengan VGA dan keyboard PS/2" /></a>
<a href="https://github.com/JhonsJSSimatupang/Sistem-pendeteksi-kebocoran-Project-MnM"><img src="./assets/card-gas.svg" width="400" alt="Deteksi gas LPG: ESP32 dan sensor MQ-6 memberi alarm lewat LCD, buzzer, dan LED" /></a>

</div>

| Repo lain | Isinya |
|:--|:--|
| [Pipeline Telematika Bus](https://github.com/JhonsJSSimatupang/PID-C-05) | Pemantauan bus kota secara real-time dengan MQTT, Kafka, dan Spark. Proyek kelompok. |
| [Server Monitoring Stack](https://github.com/JhonsJSSimatupang/Monitoring-Server) | Memantau server dan container dengan Docker, Prometheus, dan Grafana, lengkap dengan alert. |
| [SiHADIR](https://github.com/JhonsJSSimatupang/Proyek-Rekayasa-Sistem-Komputer-) | Arsitektur sistem kehadiran terintegrasi, dimodelkan di MATLAB System Composer. |

<details>
<summary><b>Proyek yang belum punya repo publik</b></summary>
<br/>

| Proyek | Isinya |
|:--|:--|
| Smart Feeder | Pemberi pakan otomatis berbasis ESP32 dan C++ |
| Coffee Vending Machine | Perancangan perangkat lunak, proyek kelompok Rekayasa Perangkat Lunak |
| Academic Information System | Portal akademik multi-peran dengan MySQL |
| KKN Sumberarum | Revitalisasi website Desa Sumberarum, Blitar |
| 3D Mechanical Design | Desain mekanik untuk cetak 3D di Fusion 360 |

</details>

## Riset: menyalakan LED tanpa kabel

Di **BAV WP5**, bagian dari proyek BioAcoustic-Vision, saya meneliti *resonant inductive power transfer*. Kuncinya ada di satu frekuensi: saat rangkaian LC beresonansi, arusnya memuncak dan daya paling mudah berpindah.

<img src="./assets/resonance.svg" width="100%" alt="Kurva resonansi rangkaian LC contoh dengan L 24 mikrohenry dan C 100 nanofarad. Arus memuncak pada 102,7 kilohertz." />

Kurva di atas memakai nilai contoh L = 24 µH, C = 100 nF, dan R = 2 Ω.

**Coba tebak:** kalau kapasitornya diganti jadi empat kali lebih besar, frekuensi resonansinya berubah jadi berapa?

<details>
<summary><b>Lihat jawabannya</b></summary>
<br/>

Turun jadi setengahnya, sekitar **51,4 kHz**. Kapasitansi ada di dalam akar, jadi empat kali lipat C hanya membagi dua frekuensinya.

```cpp
// f0 = 1 / (2π√(L·C))
float f0 = 1.0f / (2.0f * M_PI * sqrtf(L * C));
```

</details>

## Peran saya

- **Peneliti, BAV WP5:** resonant inductive power transfer
- **Asisten Laboratorium:** Robotika & Embedded System, Universitas Brawijaya
- **Chief Design Officer, SOZO STEMplay:** startup permainan anak berbasis STEM
- **KKN MMD:** revitalisasi website Desa Sumberarum, Blitar

## Bill of materials

<div align="center">
<img src="https://skillicons.dev/icons?i=arduino,cpp,py,matlab,ros,docker,kafka,prometheus,grafana,html,css,mysql&perline=12" alt="Arduino, C++, Python, MATLAB, ROS, Docker, Kafka, Prometheus, Grafana, HTML, CSS, MySQL" />
</div>
<br/>

| Bagian | Komponen |
|:--|:--|
| Mikrokontroler | ESP32, Arduino, AVR, Microchip Studio |
| FPGA dan logika digital | VHDL, Vivado, Logisim |
| Rangkaian dan PCB | EasyEDA, NI Multisim |
| Simulasi dan kontrol | MATLAB, Simulink, ROS 2 |
| Perangkat lunak dan data | C++, Python, Docker, Kafka, MySQL, SQL Data Modeler, HTML, CSS |
| Desain | Fusion 360, Canva |

<div align="center">
<br/>

Punya ide yang butuh perangkat keras dan kode sekaligus? [Kirim pesan di LinkedIn](https://linkedin.com/in/jhons-janner-samuel-s).

<img src="https://komarev.com/ghpvc/?username=JhonsJSSimatupang&label=pengunjung&color=0d4a38&labelColor=093628&style=flat-square" alt="Jumlah pengunjung" />

</div>
