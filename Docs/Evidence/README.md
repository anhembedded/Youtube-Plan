# Evidence — bản lưu các trang nguồn

Các trang web dùng làm nguồn (`Docs/README.md` §7) được tải về ngày **2026-11-03** để ai cũng kiểm lại được nội dung đã đọc, kể cả khi trang gốc đổi hoặc biến mất.

- **Cách tải:** `curl` (kiểm tra TLS bình thường, không tắt). Mỗi nguồn có tệp `SRC-nn.txt` (văn bản trích từ HTML, kèm URL, ngày tải, mã HTTP và SHA-256 của HTML gốc). Trang nhỏ hơn 400 KB còn có cả tệp `.html` gốc; trang lớn hơn chỉ lưu văn bản và hash.
- **Phạm vi chia sẻ:** repo này riêng tư (owner xác nhận trong chat, 2026-11-03). Nếu sau này mở công khai, cần xem lại việc lưu nguyên văn các trang có bản quyền (báo, trang chính sách) trước khi mở.
- **Mục đích:** chỉ để kiểm chứng và lưu vết. Bản quyền nội dung thuộc chủ trang. **Không dùng văn bản hay hình trong thư mục này trong video** (quy tắc dự án: không dùng tư liệu bên thứ ba, kịch bản viết lại nguyên bản).
- **Giới hạn:** văn bản trích tự động có thể thiếu bảng hoặc hình; trang động (YouTube Help) có thể hiển thị khác tùy thiết bị hoặc ngôn ngữ. Đây là bản chụp tại thời điểm tải.

| Nguồn | URL | HTTP | Tệp lưu | SHA-256 (16 ký tự đầu) |
| :--- | :--- | :---: | :--- | :--- |
| SRC-3 | https://support.google.com/youtube/answer/72851 | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 3ec4490a846c5567 |
| SRC-4 | https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/ | 200 | .txt + .html | 8a7e9186a7fa460c |
| SRC-5 | https://support.google.com/youtube/answer/1311392 | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 059f81011f3bbf56 |
| SRC-6 | https://support.google.com/youtube/answer/14328491 | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 67b070a30f5f6870 |
| SRC-7 | https://www.youtube.com/howyoutubeworks/product-features/recommendations/ | 200 | .txt + .html | 42a90130b60b52da |
| SRC-8 | https://support.google.com/youtube/answer/2797466 | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 780879b363f038b8 |
| SRC-9 | https://support.google.com/youtube/answer/13429240 | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 189922512cba5e57 |
| SRC-16 | https://adsense.google.com/adsense/terms | 200 | không lưu — trang chỉ là bộ chọn quốc gia; điều khoản §5 không tải được | - |
| SRC-17 | https://support.google.com/youtube/answer/2802168 | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 355f31bd71bc1d77 |
| SRC-19 | https://transparencyreport.google.com/youtube-policy/removals | 200 | không lưu — trang chỉ có khung JavaScript, không có nội dung khi tải bằng curl | - |
| SRC-21 | https://support.google.com/youtube/answer/6162278 | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 277f7f865ef6b3d2 |
| SRC-22 | https://support.google.com/youtube/answer/2801973 | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 7e481dccf3b762c8 |
| SRC-27 | https://elevenlabs.io/pricing | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 85bdd6b71d542d4c |
| SRC-28a | https://www.google.com/earth/studio/faq/ | 200 | .txt + .html | 156db2e04abcdd2e |
| SRC-28b | https://about.google/brand-resource-center/products-and-services/geo-guidelines/ | 200 | .txt + .html | 5380979eb99b32bb |
| SRC-29 | https://docs.midjourney.com/hc/en-us/articles/27870484040333-Comparing-Midjourney-Plans | 403 | không lưu — HTTP 403 khi tải; không lưu được | - |
| SRC-30 | https://www.blackmagicdesign.com/products/davinciresolve | 200 | .txt + .html | 3a8ae89c60062c9a |
| SRC-41 | https://m.thepaper.cn/newsDetail_forward_13321554 | 200 | .txt + .html | 56aecd46d8a7cc13 |
| SRC-43 | https://www.sixthtone.com/news/1007850/gansu-ultramarathon-tragedy-blamed-on-unprofessional-operations- | 200 | .txt + .html | 9bf5bd59a5c52fc7 |
| SRC-44 | https://en.wikipedia.org/wiki/Gansu_ultramarathon_disaster | 200 | .txt + .html | 2a929442b1957889 |
| SRC-48 | https://api-docs.deepseek.com/quick_start/pricing | 200 | .txt + .html | 579412351262de19 |
| SRC-49 | https://claude.com/pricing | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | f8c88bd4bcb20573 |
| SRC-51 | https://en.wikipedia.org/wiki/Jingtai_County | 200 | .txt + .html | 8045b550c2dd62b5 |
| SRC-54 | https://www.copyright.gov/help/faq/faq-protect.html | 200 | .txt + .html | e83d8ca6dce8e5d9 |
| SRC-55 | https://www.google.com/help/terms_maps/ | 200 | .txt + .html | 3b3f377c68defb59 |
| SRC-56 | https://support.google.com/youtube/answer/9314415?hl=en | 200 | .txt (HTML bỏ vì lớn) | xem đầu tệp |
| SRC-57 | https://support.google.com/youtube/answer/6175006?hl=en | 200 | .txt (HTML bỏ vì lớn) | xem đầu tệp |
| SRC-58 | (xem sổ nguồn) | 200 | .txt | xem đầu tệp |
| SRC-59 | (xem sổ nguồn) | 200 | .txt | xem đầu tệp |
| SRC-60 | (xem sổ nguồn) | 200 | .txt | xem đầu tệp |
| SRC-62 | (xem sổ nguồn) | 200 | .pdf + .txt | xem đầu tệp |
| SRC-64 | (xem sổ nguồn) | 200 | .txt | xem đầu tệp |
| SRC-65 | (xem sổ nguồn) | 200 | .txt | xem đầu tệp |
| SRC-66 | (xem sổ nguồn) | 200 | .txt | xem đầu tệp |
| SRC-68 | https://support.google.com/youtube/answer/3376882?hl=en | 200 | .txt (HTML bỏ vì lớn) | xem đầu tệp |
| SRC-69 | https://www.court.gov.cn/fabu/xiangqing/7111.html | 200 | .txt + .html | 57704957386a898c |
| SRC-70 | https://www.hurriyetdailynews.com/executed-chinese-teenager-found-innocent-18-years-on-75633 | 200 | .txt + .html | 9d563c8c05d28bf6 |
| SRC-71 | https://en.wikipedia.org/wiki/Huugjilt | 200 | .txt + .html | ea2201c8753127d0 |
| SRC-72 | https://en.wikipedia.org/wiki/Hohhot | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 6c234acab24346b3 |
| SRC-73 | https://support.google.com/youtube/answer/6162278?hl=en | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | eece2ce688729f5e |
| SRC-74 | https://podcastor.ai/blog/how-to-start-a-true-crime-youtube-channel | 200 | .txt + .html | a57b23e5c6843159 |
| SRC-75 | https://fluxnote.io/blog/true-crime-youtube-channel-guide-2026 | 200 | .txt + .html | d5cea6acef30a9b6 |
| SRC-76 | https://metmuseum.github.io/ | 200 | .txt + .html | 6fbfe3a7620d9b79 |
| SRC-77 | (kết quả truy vấn API The Met) | 200 | .txt | 3e8444896069cb48 |
| SRC-78 | https://en.wikipedia.org/wiki/Strange_Stories_from_a_Chinese_Studio | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | be18309c681d45ab |
| SRC-79 | https://en.wikipedia.org/wiki/Twenty-Four_Histories | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 4147d500195779bf |
| SRC-80 | https://en.wikipedia.org/wiki/Records_of_the_Grand_Historian | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 1267e94416cd64ff |
| SRC-81 | https://www.youtube.com/results (20 truy vấn) | 200 | .txt (bảng kết quả đã trích) | xem đầu tệp |
| SRC-82 | https://www.youtube.com/results (tìm kênh) | 200 | .txt | xem đầu tệp |
| SRC-83 | https://wikimedia.org/api/rest_v1/metrics/pageviews | 200 | .txt | xem đầu tệp |
| SRC-84 | https://www.youtube.com/results (40 truy vấn) | 200 | .txt | xem đầu tệp |
| SRC-85 | https://www.youtube.com/results (16 truy vấn) | 200 | .txt | xem đầu tệp |
| SRC-86 | https://support.google.com/youtube/answer/9528076 | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 1f071bb217c72fde |
| SRC-87 | https://en.wikipedia.org/wiki/The_Tale_of_Kieu | 200 | .txt + .html | 52a07d12f447eec0 |
| SRC-88 | https://www.youtube.com/results (25 truy vấn) | 200 | .txt | xem đầu tệp |
| SRC-89 | https://www.kapwing.com/blog/ai-slop-report-the-global-rise-of-low-quality-ai-videos/ | 200 | .txt + .html | e41f67872f00c690 |
| SRC-90 | https://www.404media.co/ai-generated-boring-history-videos-are-flooding-youtube-and-drowning-out-real-history/ | 200 | .txt + .html | c20024a1df44fba4 |
| SRC-91 | https://www.youtube.com/results (20 truy vấn) | 200 | .txt | xem đầu tệp |
| SRC-92 | https://www.youtube.com/results (10 truy vấn) | 200 | .txt | xem đầu tệp |
| SRC-93 | https://www.youtube.com/results (tìm kênh) | 200 | .txt | xem đầu tệp |
| SRC-94 | https://elevenlabs.io/pricing | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 1f18a5a71a438596 |
| SRC-95 | https://support.google.com/youtube/answer/9527654 | 200 | .txt (HTML bỏ vì lớn, chỉ lưu hash) | 23539739d6ad5566 |
| SRC-96 | (xem đầu tệp) | 200 | .txt + .html | xem đầu tệp |
| SRC-97 | (xem đầu tệp) | 200 | .txt + .html | xem đầu tệp |
| SRC-98 | (xem đầu tệp) | 200 | .txt + .html | xem đầu tệp |
| SRC-99 | (xem đầu tệp) | 200 | .txt + .html | xem đầu tệp |
| SRC-100 | (xem đầu tệp) | 200 | .txt + .html | xem đầu tệp |
| SRC-101 | (xem đầu tệp) | 200 | .txt | xem đầu tệp |
| SRC-102 | (xem đầu tệp) | 200 | .txt | xem đầu tệp |
| SRC-103 | https://www.youtube.com/results (11 truy vấn) | 200 | .txt | xem đầu tệp |
| SRC-104 | https://www.law.cornell.edu/uscode/text/17/105 | 200 | .txt + .html | xem đầu tệp |
| SRC-105 | (xem đầu tệp) | 200 | .txt + .html | xem đầu tệp |
| SRC-106 | (xem đầu tệp) | 200 | .txt + .pdf | xem đầu tệp |
| SRC-107 | (xem đầu tệp) | 200 | .txt + .html | xem đầu tệp |
| SRC-108 | (xem đầu tệp) | 200 | .txt (HTML bỏ vì lớn) | xem đầu tệp |
| SRC-109 | (xem đầu tệp) | 200 | .txt (HTML bỏ vì lớn) | xem đầu tệp |
| SRC-110 | (xem đầu tệp) | 200 | .txt | xem đầu tệp |
| SRC-111 | https://www.pewresearch.org/short-reads/2025/10/06/about-1-in-5-us-workers-now-use-ai-in-their-job-up-since-last-year/ | 200 | .txt (HTML bỏ vì lớn) | xem đầu tệp |
| SRC-112 | https://www.youtube.com/results (12 truy vấn) | 200 | .txt | xem đầu tệp |
| SRC-113 | https://www.tiktok.com/creator-academy/en/article/creator-rewards-program | 200 | .txt (HTML bỏ vì lớn; văn bản lấy từ dữ liệu nhúng của trang) | b5552f096299a6b4 |
| SRC-114 | https://support.google.com/youtube/answer/7101720 | 200 | .txt (HTML bỏ vì lớn) | 99ac2664c596fa2a |
| SRC-115 | https://support.spotify.com/us/creators/article/spotify-partner-program/ | 200 | .txt + .html | da8ecd7756f22322 |
| SRC-117 | https://multilogin.com/blog/facebook-content-monetization/ | 200 | .txt (HTML bỏ vì lớn) | eba68acc6c236547 |
| SRC-118 | https://www.shortsync.app/resources/snapchat-spotlight-monetization-2026 | 200 | .txt + .html | 119b6c2fa9332d54 |
| SRC-119 | https://postfa.st/blog/tiktok-monetization-requirements | 200 | .txt + .html | ee280545caccd394 |
| SRC-120 | https://www.tiktok.com/creator-academy/en/article/ai-generated-content-label | 200 | .txt (HTML bỏ vì lớn; văn bản lấy từ dữ liệu nhúng của trang) | 7b029e60857890e5 |
| SRC-121 | https://www.tiktok.com/creator-academy/en/article/tiktok-originality-policy | 200 | .txt (HTML bỏ vì lớn; văn bản lấy từ dữ liệu nhúng của trang) | c3bbba57b24ce34b |
| SRC-122 | https://creators.facebook.com/blog/combating-unoriginal-content/ | 200 | .txt (HTML bỏ vì lớn) | e1a44532cc00df7e |
| SRC-123 | https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/ | 200 | .txt + .html | 9281cdb9ec5a6325 |
| SRC-126 | https://github.com/metmuseum/openaccess (README) | 200 | .txt | ac9314989c15f006 |
| SRC-127 | https://www.clevelandart.org/open-access | 200 | .txt (HTML bỏ vì lớn) | 267ea7aed94b35cc |
| SRC-128 | https://www.rijksmuseum.nl/en/research/conduct-research/data/policy | 200 | .txt + .html | 2ca0572b7f532ccb |
| SRC-129 | https://api.artic.edu/api/v1/artworks?limit=1&fields=id | 200 | .txt (JSON nguyên văn) | 79085821e1b6babc |
| SRC-130 | API The Met v1.1 và Cleveland (xem đầu tệp) | 200 | .txt | xem đầu tệp |
| SRC-131 | https://www.youtube.com/results (12 truy vấn) | 200 | .txt | xem đầu tệp |
| SRC-133 | https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/ | 200 | .txt (HTML bỏ vì lớn) | 79f062940b280d14 |
| SRC-134 | https://www.pewresearch.org/race-and-ethnicity/fact-sheet/asian-americans-vietnamese-in-the-u-s/ | 200 | .txt (HTML bỏ vì lớn) | f12a1f5cbd06a376 |
| SRC-135 | https://www.icij.org/investigations/hidden-treasures/met-to-return-16-khmer-relics-linked-to-notorious-artifact-dealer/ | 200 | .txt + .html | 0603df1732f36ffa |
| SRC-136 | Europe PMC REST, PubMed 29715721 | 200 | .txt (JSON trích) | 6446f2d632f28c6f |
| SRC-137 | https://ideas.repec.org/a/aza/jdsmm0/y2017v5i4p353-369.html | 200 | .txt + .html | 39177880fa1287a6 |
| SRC-138 | https://www.cambridge.org/core/product/B0D0E1E731F522F78A4E9CFDF56C11FD | 200 | .txt (HTML bỏ vì lớn) | 43bb91038f755a29 |
| SRC-139 | https://support.google.com/youtube/answer/12504220 | 200 | .txt (HTML bỏ vì lớn) | 875fa80b500f630a |
| SRC-140 | https://support.google.com/adsense/answer/7164703 | 200 | .txt (HTML bỏ vì lớn) | ac414d752330d408 |
| SRC-250 | https://www.youtube.com/results?hl=vi&gl=VN | 200 | .tsv | d27815b0e79cb145 |
| SRC-251 | https://survey.stackoverflow.co/2025/ai | 200 | .txt | c68783f84dfed8c1 |
| SRC-252 | https://survey.stackoverflow.co/2026/ai | 200 | .txt | 8d4c91e212ce01c0 |
| SRC-253 | https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ | 200 | .txt | 0fcd9823c6307305 |
| SRC-254 | https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4 | 200 | .txt | 71974ced6921fdf5 |
| SRC-255 | https://daibieunhandan.vn/thieu-hut-so-luong-lon-nhan-su-nganh-it-10319493.html | 200 | .txt | a4a64a6b69de2553 |
| SRC-257 | https://www.youtube.com/results?hl=vi&gl=VN | 200 | .tsv | b24a1bad09284848 |
| SRC-258 | https://www.youtube.com/results?hl=en&gl=US | 200 | .tsv | ade310481552cb1d |
| SRC-259 | https://raw.githubusercontent.com/ManimCommunity/manim/main/LICENSE | 200 | .txt | c6a922fc1cfaed7a |
| SRC-261 | https://topdev.vn/TopDev_VietnamITMarketReport2023_VietnamTechTalentsReport.pdf | 200 | .txt | 16ba5b6c28b84518 |
| SRC-262 | https://metr.org/blog/2026-02-24-uplift-update/ | 200 | .txt | 2b937adf37179aa6 |
| SRC-263 | https://support.google.com/youtube/answer/13429240 | 200 | .txt | b278c9c64f3cfcf4 |
| SRC-266 | https://registry.npmjs.org/@motion-canvas/core ; https://pypi.org/pypi/manim/json | 200 | .txt | (dữ liệu sổ đăng ký, không lưu HTML) |
| SRC-269 | Owner TikTok Analytics screenshot (Video 02 v9, 2026-11-07) | — | .txt | 0102825392ed0917 |
| SRC-284 | https://openaccess-api.clevelandart.org/api/artworks/?q=1998.285 | 200 | .txt | 2ecb0c8c7d7519dc |
| SRC-285 | https://api.vam.ac.uk/v2/objects/search?q=FE.10%3A1%2C%202-1987 (V&A `FE.10:1, 2-1987`) | 200 | .txt | 86f0223b16a73534 |
| SRC-286 | https://en.wikipedia.org/wiki/Vietnamese_ceramics | 200 | .txt | e3952223ae0628df |
| SRC-287 | https://en.wikipedia.org/wiki/Chatuchak_Weekend_Market | 200 | .txt | db54199da269e44a |
| SRC-288 | https://en.wikipedia.org/wiki/Haijin | 200 | .txt | 48620f5b3b9414d9 |
| SRC-289 | https://search.artsmia.org/Vietnam | 200 | .txt | 65362774e70bc14b |
| SRC-290 | https://openaccess-api.clevelandart.org/api/artworks/?q=1917.13&cc0=1&has_image=1 | 200 | .txt | 6581690030566687 |

**Không tải được:** SRC-61 (Bigsby, HTTP 403), SRC-63 (Oosterwijk, bị chặn), SRC-16 (AdSense Terms: chỉ có bộ chọn quốc gia), SRC-19 (Transparency Report: chỉ có khung JavaScript), SRC-29 (Midjourney: HTTP 403). Các nguồn này vẫn chỉ là link trong sổ nguồn; xem lại bằng trình duyệt.

**Chưa lưu:** các nguồn không có link (SRC-11 đến SRC-15, SRC-18, SRC-20, SRC-23 đến SRC-26), các bài báo 2021 của vụ Ngao Thái (SRC-32 đến SRC-38, vụ đã bỏ), ảnh chụp màn hình và tin nhắn của owner (SRC-52, SRC-53), và SRC-42 (aqscls.com, lỗi chứng chỉ TLS).

Quan sát khi lưu: tiêu đề hiện tại của SRC-6 là "Disclosing use of GenAI content", khác tên "altered or synthetic content" mà các tài liệu cũ dùng; nội dung xem [S-5 v2 §2](../Niches/AMN-1_Extreme-Survival/Videos/baiyin-2021/S5_youtube-studio-audit.md).
| SRC-291 | https://openaccess-api.clevelandart.org/api/artworks/?accession_number=1930.189 | 200 | .json (trích đoạn dùng) | 34bd17abfa08839a |
| SRC-296 | https://collectionapi.metmuseum.org/public/collection/v1/objects/55736 | 200 | .json (trích đoạn dùng) | 5b27d4b47eebe0ca |
| SRC-297 | https://openaccess-api.clevelandart.org/api/artworks/?accession_number=1917.835 và 1917.836 | 200 | .json (trích đoạn dùng) | 5c979c95e8f33225 |
| SRC-292 | https://www.vam.ac.uk/articles/japanese-woodblock-prints-ukiyo-e | 200 | .txt (trích đoạn dùng) | 4be92f6c78486ec1 |
| SRC-293 | https://www.loc.gov/loc/lcib/0109/ukiyoe.html | 200 | .txt (trích đoạn dùng) | ccddfcdfb9bce54f |
| SRC-294 | https://www.loc.gov/exhibits/ukiyo-e/intro.html | 200 | .txt (trích đoạn dùng) | 092b87cfdff5b114 |
| SRC-295 | https://projects.mcah.columbia.edu/jaanus/node/3720 | 200 | .txt (trích đoạn dùng) | 67951eaf6a26c2a4 |
| SRC-298 | https://backlothelp.netflix.com/hc/en-us/articles/220447048-Vietnamese-Timed-Text-Style-Guide | 200 | .txt (trích đoạn dùng) | 1ef7a556dcccea1d |
| SRC-299 | https://hvdic.thivien.net/whv/%E5%8C%97 | 200 | .txt (trích đoạn dùng) | eb7d005fa5f60eb1 |
| SRC-338 | https://support.google.com/youtube/answer/72851 | 200 | .txt (trích đoạn, đọc 2026-11-13) | — |
| SRC-339 | https://support.google.com/youtube/answer/7101720 | 200 | .txt (trích đoạn, đọc 2026-11-13) | — |
| SRC-340 | https://support.google.com/youtube/answer/12843009 | 200 | .txt (trích đoạn, đọc 2026-11-13) | — |
| SRC-341 | https://support.google.com/youtube/answer/1311392 | 200 | .txt (trích đoạn, đọc 2026-11-13) | — |
| SRC-342 | https://www.youtube.com/results (tám truy vấn, đo 2026-11-13) | 200 | .tsv (kết quả trang đầu của mỗi truy vấn) | — |
| SRC-345 | https://support.google.com/youtube/answer/6162278 | 200 | .txt (trích đoạn, đọc 2026-11-13) | — |
| SRC-346 | https://www.youtube.com/results (mười truy vấn về chiến tranh Việt Nam, đo 2026-11-13) | 200 | .tsv (kết quả trang đầu) | — |
| SRC-350 | https://www.youtube.com/results (hai mươi truy vấn theo chủ đề video của AMN-13, đo 2026-11-13) | 200 | .tsv (kết quả trang đầu) | — |
| SRC-351 | https://www.myvietnamstory.org/ | 200 | .txt (trích đoạn, đọc 2026-11-13) | — |
| SRC-352 | https://www.archives.gov/faqs/ | 200 | .txt (trích đoạn, đọc 2026-11-13) | — |
| SRC-353 | https://www.loc.gov/legal/security-copyright-and-privacy/understanding-copyright/ | 200 | .txt (trích đoạn, đọc 2026-11-13) | — |
| SRC-354 | https://archive.storycorps.org/ | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-357 | https://omekas.lib.uci.edu/s/MyVietNamWar/page/LiseVo | 200 | .txt (tóm tắt, đọc 2026-11-13; các tệp PDF không mở được) | — |
| SRC-360 | https://www.youtube.com/results (tám truy vấn về thuyền nhân và tị nạn, đo 2026-11-13) | 200 | .tsv (kết quả trang đầu) | — |
| SRC-361 | https://oac.cdlib.org/findaid/ark:/13030/c8qn6dj0/ | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-365 | archives.gov, docsteach.org, nsa.gov, afhistory.af.mil (kết quả tìm web về mười chủ đề, 2026-11-13) | — | .txt (danh sách bản ghi tìm được; không phải nội dung bản ghi) | — |
| SRC-366 | nhandan.vn (40 năm Sự kiện Vịnh Bắc Bộ, 2004) | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-367 | nhandan.vn (Chiến thắng trận đầu, 2025) | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-368 | vnexpress.net (40 năm trận thắng đầu tiên, 2004) | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-369 | vov1.vov.vn (Chiến thắng trận đầu, 2025) | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-370 | baoquangninh.vn (Tháng Tám còn vọng mãi chiến công, 2026) | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-371 | edmoise.sites.clemson.edu/tonkbook2.html | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-372 | danh sách nguồn Mỹ về Vịnh Bắc Bộ (kết quả tìm web) | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-373 | ibiblio.org/hyperwar/NHC/skunks.htm (Hanyok, bản chép của Trung tâm Lịch sử Hải quân Mỹ) | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-374 | archive.seattletimes.com (AP, McNamara gặp Giáp 1995) | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-375 | spokesman.com (AP, McNamara gặp Giáp 1995) | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-376 | archives.gov/milestone-documents/tonkin-gulf-resolution | 200 | .txt (tóm tắt, đọc 2026-11-13) | — |
| SRC-544 | https://www.youtube.com/results (`hl=vi&gl=VN`, `13` truy vấn học tiếng Anh & `Global Success`, đo `2026-12-02`) | 200 | .tsv (`124` kết quả trang đầu) | — |
| SRC-558 | https://www.youtube.com/results (`hl=en&gl=US`, `12` truy vấn tiếng Việt cho AMN-16, đo `2026-12-15`) | 200 | .tsv (`215` kết quả, 1 truy vấn trả `0`) | — |
| SRC-559 | support.google.com/youtube/answer/9528076 | 200 | .txt (trích tự động, đọc 2026-12-15) | — |
| SRC-560 | support.google.com/youtube/answer/1311392 | 200 | .txt (trích tự động, đọc 2026-12-15) | — |
| SRC-561 | support.google.com/youtube/answer/9684541 | 200 | .txt (trích tự động, đọc 2026-12-15) | — |
| SRC-562 đến SRC-569 | en.wikipedia.org (`action=raw`): Aladdin, Les_Mille_et_Une_Nuits, Antoine_Galland, Edward_William_Lane, Richard_Francis_Burton, Prose_Edda, Metamorphoses, Lĩnh_Nam_chích_quái | 200 | .txt (wikitext, đọc 2026-12-15) | — |
| SRC-570 | time.com/5592303/aladdin-true-history/ | 200 | .txt (trích tự động, đọc 2026-12-15) | — |
| SRC-571 | dynamoi.com/data/youtube-adsense-rpm/vn | 200 | .txt (trích tự động, đọc 2026-12-15) | — |
| SRC-572 | support.google.com/youtube/answer/9314357 | 200 | .txt (trích tự động, đọc 2026-12-15) | — |
| SRC-573 | dynamoi.com/data/youtube-adsense-rpm/us | 200 | .txt (trích tự động, đọc 2026-12-15) | — |
| SRC-574 | gutenberg.org/ebooks/128 (pg128.txt) | 200 | .txt (trích tự động, đọc 2026-12-15) | — |
| SRC-575 | archive.org/details/lesmilleetunenui05galluoft | 200 | .txt (trích tự động, đọc 2026-12-15) | — |
| SRC-576 | fr.wikisource.org (API) | 200 | .txt (trích tự động, đọc 2026-12-15) | — |
| SRC-577 | commons.wikimedia.org (API) | 200 | .txt (trích tự động, đọc 2026-12-15) | — |
| SRC-578 | gutenberg.org/policy/permission.html | 200 | .txt (trích tự động, đọc 2026-12-15) | — |
| SRC-579 | commons.wikimedia.org (API) | 200 | .txt (đọc 2026-12-15) | — |
| SRC-580 | archive.org (advancedsearch, OCR) | 200 | .txt (đọc 2026-12-15) | — |
| SRC-581 | api.europeana.eu (API) | 200 | .txt (đọc 2026-12-15) | — |
| SRC-582 | collectionapi.metmuseum.org | 200 | .txt (đọc 2026-12-15) | — |
| SRC-583 | openaccess-api.clevelandart.org | 200 | .txt (đọc 2026-12-15) | — |
| SRC-645 | https://www.youtube.com/results | — | [Ghi chú đọc](SRC-645.txt) · [TSV](SRC-645.tsv) | — |
| SRC-646 | https://www.youtube.com/results | — | [Ghi chú đọc](SRC-646.txt) · [TSV](SRC-646.tsv) | — |
| SRC-647 | https://pubmed.ncbi.nlm.nih.gov/20587696/ | — | [Ghi chú đọc](SRC-647.txt) | — |
| SRC-648 | https://pubmed.ncbi.nlm.nih.gov/30998042/ | — | [Ghi chú đọc](SRC-648.txt) | — |
| SRC-649 | https://datareportal.com/reports/digital-2027-vietnam | — | [Ghi chú đọc](SRC-649.txt) | — |
| SRC-650 | https://support.google.com/youtube/answer/6162278?hl=en | — | [Ghi chú đọc](SRC-650.txt) | — |
| SRC-651 | https://support.google.com/youtube/answer/1311392?hl=en | — | [Ghi chú đọc](SRC-651.txt) | — |
| SRC-652 | https://support.google.com/youtube/answer/14328491?hl=en | — | [Ghi chú đọc](SRC-652.txt) | — |
| SRC-653 | https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/ | — | [Ghi chú đọc](SRC-653.txt) | — |
| SRC-654 | https://support.google.com/youtube/answer/10059070?hl=en | — | [Ghi chú đọc](SRC-654.txt) | — |
| SRC-655 | https://support.google.com/youtube/answer/7101720?hl=en | — | [Ghi chú đọc](SRC-655.txt) | — |
| SRC-656 | https://support.google.com/youtube/answer/2802268?hl=en | — | [Ghi chú đọc](SRC-656.txt) | — |
| SRC-657 | https://vieon.vn/1977-vlog.html | — | [Ghi chú đọc](SRC-657.txt) | — |
| SRC-658 | https://support.google.com/youtube/answer/2797466?hl=en | — | [Ghi chú đọc](SRC-658.txt) | — |
| SRC-659 | https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/ | — | [Ghi chú đọc](SRC-659.txt) | — |
| SRC-660 | https://support.google.com/youtube/blog/451804019/updates-to-the-youtube-partner-program-new-earning-opportunities-changes-to-eligibility?hl=en | — | [Ghi chú đọc](SRC-660.txt) | — |
| SRC-662 | https://vov.vn/xa-hoi/tam-su-dam-nuoc-mat-va-ky-uc-kinh-hoang-cua-nhung-co-gai-ban-dam-459768.vov | — | [Ghi chú đọc](SRC-662.txt) | — |
| SRC-663 | https://www.ilo.org/sites/default/files/wcmsp5/groups/public/%40asia/%40ro-bangkok/%40ilo-hanoi/documents/publication/wcms_524918.pdf | — | [Ghi chú đọc](SRC-663.txt) | — |
| SRC-664 | https://ww.viet-studies.com/kinhte/RemiitancesFromSingapore_GlobalNetwork.pdf#page=7 | — | [Ghi chú đọc](SRC-664.txt) | — |
| SRC-665 | https://www.jstage.jst.go.jp/article/seas/14/3/14_25008/_html/-char/ja | — | [Ghi chú đọc](SRC-665.txt) | — |
| SRC-666 | https://vnexpress.net/lay-chong-vi-tien-gio-toi-phai-tra-gia-5102543.html | — | [Ghi chú đọc](SRC-666.txt) | — |
| SRC-667 | https://tiengchuong.chinhphu.vn/loi-dung-chuc-vu-quyen-han-de-bao-ke-mua-ban-dam-se-bi-phat-toi-75-trieu-dong-11325110800402258.htm | — | [Ghi chú đọc](SRC-667.txt) | — |
| SRC-668 | https://support.google.com/youtube/answer/2802002?hl=en | — | [Ghi chú đọc](SRC-668.txt) | — |
| SRC-669 | https://transparency.meta.com/policies/community-standards/sexual-solicitation/?locale=en_US | 200 | [Ghi chú đọc](SRC-669.txt) | 2cfe5336c2a63cdd |
| SRC-670 | https://www.facebook.com/help/1257205004624246?locale=en_US | 200 | [Ghi chú đọc](SRC-670.txt) | 68f81e73aa90b80f |
| SRC-671 | https://www.facebook.com/business/help/1348682518563619?locale=en_US | 200 | [Ghi chú đọc](SRC-671.txt) | 4d21ea4cf8b8653e |
| SRC-672 | https://about.fb.com/news/2026/03/creator-fast-track-grow-your-audience-earn-money-on-facebook/ | — | [Ghi chú đọc](SRC-672.txt) | — |
