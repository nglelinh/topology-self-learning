"""Lời dẫn tiếng Việt cho reel coffee_donut.py (public/videos/reels/coffee-donut-morph_vi.mp4, 150 giây).

Bản phát hành đầu tiên: video im lặng, chưa thu lời. Khi thu (Gemini TTS, giọng Algenib), mỗi đoạn phải đọc xong
trước mốc của đoạn sau; nếu dài hơn thì kéo dài cảnh trong coffee_donut.py rồi render lại, không tăng tốc giọng.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên (chỉ phần được đọc).
Mỗi câu ứng với một thay đổi hình trên màn hình (ghi ở chú thích ngay dưới).
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, 'hook',
     'Người ta hay đùa rằng: nhà tô-pô học không phân biệt được cốc cà phê với bánh donut. '
     'Nghe như chuyện đãng trí, nhưng thật ra đó là một định lý nghiêm túc.'),
    # 0.3–2.6 cốc hiện ra giữa vòng sàn; 2.6–10 camera xoay chậm quanh cốc
    (11.0, 'rules',
     'Luật chơi của tô-pô rất đơn giản: bạn được kéo giãn, uốn cong, bóp lại tuỳ thích. '
     'Nhưng không được cắt rách, và không được dán hai chỗ vào nhau.'),
    # 11–18 cốc bị ép xuống rồi kéo cao, ba nhãn ✓ hiện lần lượt; 19–20 hai nhãn ✗ cắt, ✗ dán
    (23.8, 'hole',
     'Hãy nhìn cái quai. Quai cốc tạo ra một lỗ xuyên qua. '
     'Mình luồn một vòng sáng qua lỗ đó, và bắt đầu đếm: cốc có đúng một lỗ.'),
    # 23.6–25.4 bút vẽ vòng sáng quanh quai; 24.5 bộ đếm "số lỗ xuyên qua: 1" hiện ra; 25.9 vòng chớp
    (28.8, 'fill',
     'Còn lòng cốc thì sao? Đổ đầy cà phê vào là thấy ngay: lòng cốc chỉ là một chỗ lõm, không xuyên qua đâu cả.'),
    # 29–37 cà phê dâng lên tới miệng cốc, camera nghiêng xuống nhìn mặt cà phê
    (38.4, 'morph',
     'Bây giờ cho thân cốc co dần lại, chui vào bên trong quai. '
     'Quai thì phình to ra. Để ý vòng sáng: nó vẫn luồn qua lỗ suốt từ đầu đến cuối. '
     'Đặt nằm xuống, mình có một chiếc bánh donut, tức là mặt xuyến.'),
    # 38.5–64 thân cốc co, quai phình, màu gốm chuyển sang màu bột, camera bay vòng quanh;
    # 56–64 xuyến xoay nằm ngang; 64–69 phủ lớp kem hồng và cốm màu
    (75.2, 'reverse',
     'Quay ngược lại cũng được: donut biến về cái cốc, rồi lại thành donut. '
     'Một phép biến đổi liên tục, có biến đổi ngược cũng liên tục, gọi là phép đồng phôi. '
     'Vậy cốc cà phê đồng phôi với bánh donut.'),
    # 75.5–84 chạy ngược về cốc rỗng; 86–94.5 đổ đầy và biến thành donut lần nữa; dòng chữ "cốc cà phê ≅ bánh donut"
    (95.4, 'sphere',
     'Còn quả bóng thì sao? Đặt mặt cầu cạnh mặt xuyến. '
     'Trên mặt cầu, mình thả một vòng dây, cho nó trượt lên đỉnh, nó co lại thành một điểm.'),
    # 95–99 donut lùi sang phải, mặt cầu lớn dần bên trái; 102.5–108.5 vòng trên mặt cầu trượt lên cực bắc, co thành điểm
    (111.0, 'stuck',
     'Trên mặt xuyến, vòng luồn qua lỗ cố co lại, nhưng bị kẹt. '
     'Vòng chạy quanh lỗ cũng thế, co vào tới mép lỗ là hết đường. '
     'Vì vậy mặt cầu không đồng phôi với mặt xuyến.'),
    # 111.5–116.5 vòng quanh ống xuyến co lại, 116.5 rung và đổi đỏ "kẹt ✗"; 120.5–125.5 vòng quanh lỗ co vào mép trong, đổi đỏ
    (130.0, 'summary',
     'Tóm lại: cốc cà phê, bánh donut và mặt xuyến đều có một lỗ. Mặt cầu không có lỗ nào. '
     'Đặc trưng Euler của mặt cầu là hai, của mặt xuyến là không. '
     'Đố bạn: một cái cốc có hai quai thì đồng phôi với mặt nào? Trả lời ở phần bình luận nhé.'),
    # 130–133 camera lùi xa, hai mặt nổi lên trên; 131, 133, 135 ba dòng tóm tắt; 138 câu đố
]

CAPTION = ('Cốc cà phê ≅ bánh donut: thân cốc co lại, quai phình thành mặt xuyến, lỗ luôn còn nguyên. '
           'Trên mặt cầu S² mọi vòng co về một điểm, trên mặt xuyến T² thì không ⇒ S² ≇ T². '
           'χ(S²) = 2, χ(T²) = 0.')
