# Probe log

ffprobe run on 2026-12-14 from the build host (Turkey residential ISP).
`ok` means ffprobe read a video stream; geo-blocked and restricted CDNs may still
work from other networks and should be re-checked from the target network.

| # | Channel | Status | Stream |
|---|---------|--------|--------|
| 1 | ATV (Turkiye) (1080p) | ok | 1920x1080 h264 |
| 2 | Kanal D (Turkiye) (1080p) | ok | 1920x1080 h264 |
| 3 | NOW (720p) | ok | 1280x720 h264 |
| 4 | TRT 1 (1440p) | ok | 640x360 h264 |
| 5 | Show TV (1080p) [Geo-blocked] | ok | 1920x1080 h264 |
| 6 | Star TV (Turkiye) (720p) | ok | 1280x720 h264 |
| 7 | TV 8 (1080p) | ok | 1920x1080 h264 |
| 8 | Kanal 7 (1080p) [Not 24/7] | ok | 1920x1080 h264 |
| 9 | Beyaz TV (1080p) | ok | 1920x1080 h264 |
| 10 | TRT Haber (720p) | timeout | >12s |
| 11 | Sozcu TV (1080p) | ok | 1920x1080 h264 |
| 12 | CNN Turk (1080p) | ok | 1920x1080 h264 |
| 13 | TRT Spor (1080p) [Geo-blocked] | ok | 1280x720 h264 |
| 14 | TRT Belgesel (720p) | ok | 640x360 h264 |
| 15 | TRT Cocuk (1440p) | ok | 1280x720 h264 |
| 16 | 360 TV (720p) [Not 24/7] | ok | 1920x1080 h264 |
| 17 | DMAX (Turkiye) (1080p) | ok | 1920x1080 hevc |
| 18 | A Spor SD (1080p) | ok | 1920x1080 h264 |
| 19 | NTV (Turkiye) (1080p) | ok | 0x0 h264 |
| 20 | Cartoon Network (Turkiye) | ok | 1920x1080 h264 |
| 21 | TGRT Haber (720p) | ok | 1280x720 h264 |
| 22 | Minika Cocuk (720p) | timeout | >12s |
| 23 | TV 4 (1080p) | error | https://turkmedya-live.ercdn.net/tv4/tv4.m3u8: Server returned 404 Not Found |
| 24 | TV8.5 | error | https://mn-nl.mncdn.com/blutv_tv8_5/smil:tv8_5_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 25 | Ülke TV (720p) | error | https://mn-nl.mncdn.com/blutv_ulketv2/live.m3u8: Error number -10054 occurred |
| 26 | Haber Global (720p) [Not 24/7] | ok | 1280x720 h264 |
| 27 | TRT Muzik (720p) | ok | 0x0 h264 |
| 28 | TRT Spor Yildiz (1440p) [Geo-blocked] | ok | 1280x720 h264 |
| 29 | Bi Kanal (1080p) | ok | 1920x1080 h264 |
| 30 | Halk TV SD (1080p) | ok | 1920x1080 h264 |
| 31 | TRT Kurdi (720p) | ok | 1280x720 h264 |
| 32 | TRT 2 (1440p) [Geo-blocked] | ok | 1280x720 h264 |
| 33 | TRT Genc (1440p) [Geo-blocked] | ok | 0x0 h264 |
| 34 | 24 TV (1080p) | ok | 1920x1080 h264 |
| 35 | A Haber (1080p) | ok | 1920x1080 h264 |
| 36 | A News (1080p) | ok | 1280x720 h264 |
| 37 | A Para (1080p) | ok | 1920x1080 h264 |
| 38 | A2TV (1080p) | timeout | >12s |
| 39 | ATV Alanya (1080p) | ok | 1280x720 h264 |
| 40 | Agro TV (Turkiye) (1080p) | ok | 0x0 h264 |
| 41 | Alanya Posta TV (1080p) | error | https://api-tv3.yayin.com.tr/postatv/postatv/playlist.m3u8: I/O error |
| 42 | Altas TV (1080p) | error | https://edge1.socialsmart.tv/altastv/bant1/playlist.m3u8: I/O error |
| 43 | Anadolu Net TV (1080p) | ok | 1920x1080 h264 |
| 44 | Benguturk TV (1080p) | error | http://185.234.111.229:8000/play/a05u: Error number -138 occurred |
| 45 | CNBC-e (1080p) | ok | 1920x1080 h264 |
| 46 | Cekmekoy TV (1080p) | error | https://cdn-cekmekoybeltv.yayin.com.tr/cekmekoybeltv/cekmekoybeltv_1080p/playlist.m3u8: I/O error |
| 47 | Cine 1 (1080p) | ok | 1920x1080 h264 |
| 48 | Disney Jr. (Turkiye) (1080p) [Geo-blocked] | ok | 1920x1080 h264 |
| 49 | Diyanet TV (1080p) | ok | 1920x1080 h264 |
| 50 | ERTV (1080p) [Geo-blocked] | ok | 1920x1080 h264 |
| 51 | ETV Manisa (1080p) [Not 24/7] | error | https://edge1.socialsmart.tv/manisaetv/bant1/playlist.m3u8: I/O error |
| 52 | Edessa TV (1080p) | ok | 1920x1080 h264 |
| 53 | Elsharq TV (1080p) [Not 24/7] | ok | 1280x720 h264 |
| 54 | EuroStar (1080p) | ok | 1920x1080 h264 |
| 55 | Eurosport 1 Turkiye (1080p) | ok | 1280x720 h264 |
| 56 | Flash Haber TV (1080p) | ok | 1920x1080 h264 |
| 57 | GZT (1080p) | error | https://gzttv-live.lg.mncdn.com/gzttv/gzttv/playlist.m3u8: Server returned 404 Not Found |
| 58 | HTSpor TV (1080p) | ok | 1920x1080 h264 |
| 59 | Ilke TV (1080p) | ok | 1920x1080 h264 |
| 60 | KN Music TV (1080p) | error | https://cdn4.yayin.com.tr/kntv/tracks-v1a1/mono.m3u8: Server returned 403 Forbidden (access denied) |
| 61 | KRT (1080p) | ok | 1920x1080 h264 |
| 62 | Kanal 23 (1080p) | ok | 852x480 h264 |
| 63 | Kanal 3 (1080p) [Not 24/7] | error | https://live.artidijitalmedya.com/artidijital_kanal3/kanal3/playlist.m3u8: Server returned 404 Not Found |
| 64 | Kanal Hayat (1080p) | error | https://tbn02a.ltnschedule.com/hls/nx21i.m3u8: I/O error |
| 65 | Kayi TV (1080p) | ok | 1920x1080 h264 |
| 66 | Kent Turk (1080p) [Not 24/7] | ok | 1920x1080 h264 |
| 67 | Kocaeli TV (1080p) | ok | 1920x1080 h264 |
| 68 | Lalegul TV (1080p) | ok | 1280x720 h264 |
| 69 | Luys TV (1080p) | ok | 1920x1080 h264 |
| 70 | MTurk TV (1080p) | error | https://edge1.socialsmart.tv/muglaturk/bant1/playlist.m3u8: I/O error |
| 71 | MaviKaradeniz TV (1080p) [Not 24/7] | ok | 1280x720 h264 |
| 72 | Med Muzik (1080p) | ok | 1920x1080 h264 |
| 73 | Mekameleen TV (1080p) | timeout | >12s |
| 74 | Meltem TV (1080p) | ok | 1280x720 h264 |
| 75 | Moj TV (1080p) | ok | 1280x720 h264 |
| 76 | National Geographic Wild (Turkiye) (1080p) [Geo-blocked] | timeout | >12s |
| 77 | On4 TV (1080p) | error | https://edge1.socialsmart.tv/on4/bant1/playlist.m3u8: I/O error |
| 78 | Pati TV (1080p) | ok | 1920x1080 h264 |
| 79 | Power Dance (1080p) | ok | 1920x1080 h264 |
| 80 | Power Love (1080p) | ok | 1920x1080 h264 |
| 81 | Power TV (Turkiye) (1080p) | ok | 1920x1080 h264 |
| 82 | PowerTurk Akustik (1080p) | ok | 1920x1080 h264 |
| 83 | PowerTurk Slow (1080p) | ok | 1920x1080 h264 |
| 84 | PowerTurk Taptaze (1080p) | ok | 1920x1080 h264 |
| 85 | Qaf TV (1080p) | error | https://customer-9vqui33qma2rownb.cloudflarestream.com/7792e558fe54e23bdd4b462ec275cdba/manifest/video.m3u8: I/O error |
| 86 | Sat 7 Turk (1080p) | ok | 1280x720 h264 |
| 87 | Semerkand TV (1080p) [Not 24/7] | ok | 1920x1080 h264 |
| 88 | Sercem TV (1080p) | ok | 1920x1080 h264 |
| 89 | Show Turk (1080p) | ok | 1920x1080 h264 |
| 90 | TJK TV (1080p) | timeout | >12s |
| 91 | TJK TV 2 (1080p) [Not 24/7] | timeout | >12s |
| 92 | TRT 3 (1080p) | error | https://vuvuu-geil-m3u8.yaskar661.workers.dev/?url=https%3A%2F%2Fvavoo.to%2Fvavoo-iptv%2Fplay%2F418740351278f04c94b243: Server returned 429 Too Many Requests |
| 93 | TV 264 (1080p) | ok | 1920x1080 h264 |
| 94 | TV 4 (1080p) | ok | 1920x1080 h264 |
| 95 | TV 42 (1080p) | error | https://canliyayin.tv42.com.tr/memfs/0c8c4bc7-550a-4239-8e3d-6f4d768391bb.m3u8: Server returned 404 Not Found |
| 96 | TVNET (Turkiye) (1080p) | error | https://tvnet-live.lg.mncdn.com/tvnet/tvnet/playlist.m3u8: Server returned 404 Not Found |
| 97 | Tele 1 (1080p) | ok | 1920x1080 h264 |
| 98 | Tivibu Spor (1080p) | ok | 1280x720 h264 |
| 99 | Turksat Tanitim (1080p) [Geo-blocked] | error | http://176.65.153.26:6004/play/a02s/index.m3u8: Server returned 403 Forbidden (access denied) |
| 100 | Vav TV (1080p) | ok | 1920x1080 h264 |
| 101 | beIN Sports 1 Turk (1080p) | error | https://vuvuu-geil-m3u8.yaskar661.workers.dev/?url=https%3A%2F%2Fvavoo.to%2Fvavoo-iptv%2Fplay%2F300113394ceebba66c8ad: Server returned 429 Too Many Requests |
| 102 | BabyTV Turkiye (1080p) [Geo-blocked] | timeout | >12s |
| 103 | FX (1080p) [Geo-blocked] | timeout | >12s |
| 104 | Habertürk TV (1080p) | error | https://ciner-live.daioncdn.net/haberturktv/haberturktv.m3u8: Server returned 403 Forbidden (access denied) |
| 105 | National Geographic (1080p) [Geo-blocked] | timeout | >12s |
| 106 | TV 100 (1080p) | error | https://tv100-live.daioncdn.net/tv100/tv100.m3u8: I/O error |
| 107 | TV 8 (1080p) | timeout | >12s |
| 108 | Teve2 (1080p) | error | https://demiroren-live.daioncdn.net/teve2/teve2.m3u8: Server returned 403 Forbidden (access denied) |
| 109 | AS TV (Turkiye) (900p) | ok | 1920x1080 h264 |
| 110 | 4U TV (720p) | ok | 1280x720 h264 |
| 111 | Aksu TV (720p) | ok | 1280x720 h264 |
| 112 | Al-Rafidain TV (720p) [Not 24/7] | error | https://arrafidain.tvplayer.online/arrafidaintv/source/playlist.m3u8: Server returned 5XX Server Error reply |
| 113 | Al-Zahra TV Turkic (720p) [Not 24/7] | ok | 1280x720 h264 |
| 114 | BRTV (Turkiye) (720p) [Geo-blocked] | ok | 1280x720 h264 |
| 115 | Bir TV (720p) | ok | 1280x720 h264 |
| 116 | Bloomberg HT (720p) | error | https://ciner-live.daioncdn.net/bloomberght/bloomberght.m3u8: Server returned 403 Forbidden (access denied) |
| 117 | Bursa TV (720p) [Not 24/7] | error | https://win1.yayin.com.tr/bursatv/bursatv/playlist.m3u8: I/O error |
| 118 | Ciftci TV (720p) [Not 24/7] | ok | 1280x720 h264 |
| 119 | DHA (720p) [Not 24/7] | ok | 1280x720 h264 |
| 120 | Deniz Postasi TV (720p) [Not 24/7] | ok | 1280x720 h264 |
| 121 | Diyar TV (720p) | ok | 1280x720 h264 |
| 122 | Dream Turk (720p) | ok | 426x240 h264 |
| 123 | ES TV (720p) | ok | 1280x720 h264 |
| 124 | ETV Kayseri (720p) | ok | 1280x720 h264 |
| 125 | Ekoturk (720p) | ok | 1280x720 h264 |
| 126 | Erzurum Web TV (720p) | error | https://win29.yayin.com.tr/erzurumwebtv/erzurumwebtv/iptvdelisi.m3u8: Server returned 404 Not Found |
| 127 | Euro D (720p) | ok | 426x240 h264 |
| 128 | FB TV (720p) | ok | 1280x720 h264 |
| 129 | Finans Turk TV (720p) | ok | 1280x720 h264 |
| 130 | Fortuna TV (720p) | error | https://edge1.socialsmart.tv/ftvturk/bant1/playlist.m3u8: I/O error |
| 131 | Guneydogu TV (720p) | error | https://edge1.socialsmart.tv/gtv/bant1/playlist.m3u8: I/O error |
| 132 | Haber61 TV (720p) [Not 24/7] | ok | 854x480 h264 |
| 133 | Icel TV (720p) [Not 24/7] | error | https://edge1.socialsmart.tv/iceltv/bant1/playlist.m3u8: I/O error |
| 134 | Kanal 12 (720p) | ok | 1280x720 h264 |
| 135 | Kanal 15 (720p) [Not 24/7] | ok | 1280x720 h264 |
| 136 | Kanal 26 (720p) [Not 24/7] | ok | 1280x720 h264 |
| 137 | Kanal 32 (720p) [Not 24/7] | error | https://edge1.socialsmart.tv/kanal32/bant1/playlist.m3u8: I/O error |
| 138 | Kanal 33 (720p) [Not 24/7] | error | https://edge1.socialsmart.tv/kanal33/bant1/playlist.m3u8: I/O error |
| 139 | Kanal 34 (720p) [Not 24/7] | error | https://vdo.digitalbox.xyz:3266/live/kanal34tvlive.m3u8: I/O error |
| 140 | Kanal 58 (720p) [Not 24/7] | ok | 1280x720 h264 |
| 141 | Kanal 7 Avrupa (720p) [Not 24/7] | ok | 1920x1080 h264 |
| 142 | Kanal Firat (720p) [Not 24/7] | ok | 1280x720 h264 |
| 143 | Kanal V (720p) [Not 24/7] | ok | 1280x720 h264 |
| 144 | Konya Olay TV (720p) | ok | 1280x720 h264 |
| 145 | Kral Pop TV (720p) | no-video | no video stream |
| 146 | Life TV (Turkiye) (720p) [Not 24/7] | ok | 1920x1080 h264 |
| 147 | Line TV (720p) [Not 24/7] | error | https://edge1.socialsmart.tv/linetv/bant1/playlist.m3u8: I/O error |
| 148 | Minika Go (720p) | ok | 1280x720 h264 |
| 149 | Natural TV (720p) [Not 24/7] | error | http://broadcasttr.com:1935/naturaltv/bant1/playlist.m3u8: Error number -138 occurred |
| 150 | Number 1 Ask (720p) | ok | 1280x720 h264 |
| 151 | Number 1 Damar (720p) | ok | 1280x720 h264 |
| 152 | Number 1 Dance (720p) | ok | 1280x720 h264 |
| 153 | Number 1 TV (720p) | ok | 1280x720 h264 |
| 154 | OlayTurk TV (720p) [Geo-blocked] | ok | 1920x1080 h264 |
| 155 | PowerTurk TV (720p) | ok | 1920x1080 h264 |
| 156 | Saban TV (720p) | error | https://radyotelekomtv.com/player/m3u8/f602c115ad39b05b388785cd07bb0027/f602c115ad39b05b388785cd07bb0027.m3u8: Server returned 401 Unauthorized (authorization failed) |
| 157 | Spacetoon Turkey (720p) [Not 24/7] | ok | 1280x720 h264 |
| 158 | Sun RTV (720p) [Not 24/7] | ok | 1280x720 h264 |
| 159 | TBMM TV (720p) | ok | 1280x720 h264 |
| 160 | TRT Avaz (720p) | ok | 0x0 h264 |
| 161 | TRT Diyanet Cocuk (720p) | ok | 0x0 h264 |
| 162 | TRT EBA Ortaokul (720p) | ok | 1280x720 h264 |
| 163 | TRT EBA Ilkokul (720p) | error | https://tv-e-okul00.medya.trt.com.tr/master.m3u8: Invalid data found when processing input |
| 164 | TRT EBA Lise (720p) | timeout | >12s |
| 165 | TRT Turk (720p) | ok | 640x360 h264 |
| 166 | TV 1 (Turkiye) (720p) | error | https://edge1.socialsmart.tv/tv1/bant1/playlist.m3u8: I/O error |
| 167 | TV 41 (720p) [Not 24/7] | error | http://stream.taksimbilisim.com:1935/tv41/bant1/TV41.m3u8: Error number -138 occurred |
| 168 | TV 52 (720p) [Not 24/7] | error | https://edge1.socialsmart.tv/tv52/bant1/playlist.m3u8: I/O error |
| 169 | Tempo TV (720p) | ok | 1280x720 h264 |
| 170 | Tivi 6 (720p) | ok | 1280x720 h264 |
| 171 | Ton TV (720p) [Not 24/7] | error | https://live.artidijitalmedya.com/artidijital_tontv/tontv/playlist.m3u8: Server returned 404 Not Found |
| 172 | TurkHaber TV (720p) | error | https://edge1.socialsmart.tv/turkhaber/bant1/playlist.m3u8: I/O error |
| 173 | Urfa Natik TV (720p) | ok | 1920x1080 h264 |
| 174 | Van 65 TV (720p) | ok | 1280x720 h264 |
| 175 | Viasat History (Turkiye) (720p) | error | https://nord.ayakkabiparti.lol/viasathistory/index.m3u8: Invalid data found when processing input |
| 176 | YOL TV (720p) | ok | 1280x720 h264 |
| 177 | Zarok TV (720p) | ok | 1920x1080 h264 |
| 178 | 360 TV (720p) [Not 24/7] | error | https://turkmedya-live.ercdn.net/tv360/tv360.m3u8: Server returned 404 Not Found |
| 179 | Akit TV (720p) | error | https://akittv-live.ercdn.net/akittv/akittv.m3u8: I/O error |
| 180 | Bizimev TV (720p) | error | https://mn-nl.mncdn.com/blutv_bizimev/bizimev_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 181 | Flash TV (720p) | error | https://mn-nl.mncdn.com/blutv_flashtv/live.m3u8: Error number -10054 occurred |
| 182 | Number 1 Türk (720p) | error | https://mn-nl.mncdn.com/blutv_nr1turk2/live.m3u8: Error number -10054 occurred |
| 183 | TRT EBA Ortaokul (720p) | ok | 1280x720 h264 |
| 184 | Tabii Spor 6 (720p) [Geo-blocked] | error | https://vbtob9hyq58eiophct5qctxr2.medya.trt.com.tr/master.m3u8: I/O error |
| 185 | ATV Avrupa (576p) | error | https://flaskapihls-atv-avrupa-hd-trkvzlive.onrender.com/hls_stream/master.m3u8: Server returned 5XX Server Error reply |
| 186 | Almahriah TV (576p) | ok | 1024x576 h264 |
| 187 | Aras TV (576p) [Not 24/7] | ok | 1080x720 h264 |
| 188 | Dost TV (576p) | ok | 480x576 h264 |
| 189 | Kay TV (576p) [Geo-blocked] | ok | 1280x720 h264 |
| 190 | Mercan TV (576p) [Not 24/7] | ok | 720x576 h264 |
| 191 | MovieSmart Turk (576p) | error | http://playhdnewjj.xyz:8080/recc121412/KVqfhtdJ2nQ7/174: Error number -10054 occurred |
| 192 | TGRT Belgesel (576p) [Not 24/7] | no-video | no video stream |
| 193 | TV Den (576p) [Not 24/7] | ok | 832x468 h264 |
| 194 | Bric ve Satranc TV (480p) [Not 24/7] | ok | 854x480 h264 |
| 195 | Hunat TV (480p) [Not 24/7] | error | https://59cba4d34b678.streamlock.net/canlitv/hunattv/playlist.m3u8: Error number -138 occurred |
| 196 | OBB TV (480p) | ok | 1920x1080 h264 |
| 197 | Thaqalayn TV (480p) | ok | 854x480 h264 |
| 198 | BBC Earth Turkiye | error | https://nord.ayakkabiparti.lol/bbc/index.m3u8: Invalid data found when processing input |
| 199 | BBC First Turkiye | timeout | >12s |
| 200 | Cay TV (1080i) [Geo-blocked] | error | https://edge1.socialsmart.tv/caytv/bant1/playlist.m3u8: I/O error |
| 201 | Eurosport 2 Turkiye | error | https://andro.mangeinde4.lat/checklist/androstreamlivees2.m3u8: Error number -138 occurred |
| 202 | Persiana Turkiye | ok | 1280x720 h264 |
| 203 | RTG int. | ok | 720x576 h264 |
| 204 | Trabzon Buyuksehir Belediyesi TV | ok | 1920x1080 h264 |
| 205 | A2 TV | error | https://mn-nl.mncdn.com/blutv_a2/smil:a2_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 206 | Ekotürk TV | error | https://mn-nl.mncdn.com/blutv_ekoturk/smil:ekoturk_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 207 | Er TV | error | https://mn-nl.mncdn.com/blutv_ertv/smil:ertv_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 208 | Euro Star | error | https://xrklj56s.rocketcdn.com/eurostar.smil/chunklist.sltur.m3u8: I/O error |
| 209 | Habertürk | error | https://mn-nl.mncdn.com/blutv_haberturk/smil:haberturk_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 210 | Kanal 24 | error | https://mn-nl.mncdn.com/blutv_kanal24/smil:kanal24_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 211 | Kanal B | error | https://mn-nl.mncdn.com/blutv_kanalb/smil:kanalb_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 212 | Kon TV | error | https://mn-nl.mncdn.com/blutv_kontv/smil:kontv_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 213 | Kral Pop | error | http://bqgsd19q.rocketcdn.com/kralpop.smil/chunklist.sltur.m3u8: I/O error |
| 214 | Kral TV | error | http://mid5dg6m.rocketcdn.com/kraltv.smil/chunklist.sltur.m3u8: I/O error |
| 215 | Number One HD | error | https://n10101m.mediatriple.net/videoonlylive/mtkgeuihrlfwlive/broadcast_5c9e17cd59e8b.smil/playlist.m3u8: Error number -138 occurred |
| 216 | Power HD | error | https://mn-nl.mncdn.com/blutv_power/smil:power_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 217 | Power HD Türk | error | https://mn-nl.mncdn.com/blutv_powerturk/smil:powerturk_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 218 | Selçuk Sports - Alternatif 1 | error | https://528dc4ef17d725ed.mediapackage.eu-central-1.amazonaws.com/out/v1/eb0737453a18465699f31a622649ded5/manifest_1.m3u8: Server returned 403 Forbidden (access denied) |
| 219 | Selçuk Sports - Alternatif 2 | error | https://528dc4ef17d725ed.mediapackage.eu-central-1.amazonaws.com/out/v1/eb0737453a18465699f31a622649ded5/manifest_2.m3u8: Server returned 403 Forbidden (access denied) |
| 220 | Selçuk Sports - Alternatif 3 | error | https://528dc4ef17d725ed.mediapackage.eu-central-1.amazonaws.com/out/v1/eb0737453a18465699f31a622649ded5/manifest_3.m3u8: Server returned 403 Forbidden (access denied) |
| 221 | Selçuk Sports - Alternatif 4 | error | https://528dc4ef17d725ed.mediapackage.eu-central-1.amazonaws.com/out/v1/eb0737453a18465699f31a622649ded5/manifest_4.m3u8: Server returned 403 Forbidden (access denied) |
| 222 | Selçuk Sports - Alternatif 5 | error | https://528dc4ef17d725ed.mediapackage.eu-central-1.amazonaws.com/out/v1/eb0737453a18465699f31a622649ded5/manifest_5.m3u8: Server returned 403 Forbidden (access denied) |
| 223 | Selçuk Sports - Alternatif 6 | error | https://528dc4ef17d725ed.mediapackage.eu-central-1.amazonaws.com/out/v1/eb0737453a18465699f31a622649ded5/manifest_6.m3u8: Server returned 403 Forbidden (access denied) |
| 224 | Sports TV | error | https://mn-nl.mncdn.com/blutv_sportstv/smil:sportstv_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 225 | TLC Tv | error | https://www.youtube.com/watch?v=IMy6RvwMJLs: Invalid data found when processing input |
| 226 | TRT Arabi | error | https://tv-trtarabi.live.trt.com.tr/master.m3u8: I/O error |
| 227 | TRT World | error | https://tv-trtworld.live.trt.com.tr/master.m3u8: I/O error |
| 228 | Tay TV | error | https://mn-nl.mncdn.com/blutv_taytv/smil:taytv_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 229 | UçanKuş TV | error | https://mn-nl.mncdn.com/blutv_ucankus/ucankus_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 230 | Vuslat TV | error | https://mn-nl.mncdn.com/blutv_vuslattv/smil:vuslattv_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 231 | Woman TV | error | https://mn-nl.mncdn.com/blutv_womankadin/smil:womankadin_sd.smil/playlist.m3u8: Error number -10054 occurred |
| 232 | Yaban TV | error | https://59cba4d34b678.streamlock.net/live1/yabantv/playlist.m3u8: Error number -138 occurred |
| 233 | eba tv - Lise | error | https://tv-e-okul02.live.trt.com.tr/master.m3u8: I/O error |
| 234 | eba tv - Ortaokul | error | https://tv-e-okul01.live.trt.com.tr/master.m3u8: I/O error |
| 235 | eba tv - İlkokul | error | https://tv-e-okul00.live.trt.com.tr/master.m3u8: I/O error |
| 236 | CGTN Documentary | error | https://mn-nl.mncdn.com/dogusdyg_drone/cgtn/playlist.m3u8: Error number -10054 occurred |
| 237 | TMB TV | error | https://www.tvkaista.net/stream-forwarder/get.php?x=TMBTV: Server returned 5XX Server Error reply |
