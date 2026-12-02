"""Lời dẫn tiếng Việt cho reel gluing_surfaces.py (public/videos/reels/gluing-square-surfaces_vi.mp4, 150 giây).

Bản phát hành đầu tiên: video im lặng, chưa thu lời. Khi thu (Gemini TTS, giọng Algenib), mỗi đoạn phải đọc xong
trước mốc của đoạn sau; nếu dài hơn thì kéo dài cảnh trong gluing_surfaces.py rồi render lại, không tăng tốc giọng.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên (chỉ phần được đọc).
Mỗi câu ứng với một thay đổi hình trên màn hình (ghi ở chú thích ngay dưới).
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, 'square',
     'Mình có một tờ giấy vuông. Hai cạnh ngang mang chữ a, hai cạnh dọc mang chữ b, cạnh nào cũng có mũi tên. '
     'Chỉ với tờ giấy này, ta sẽ dựng được cả một họ mặt cong.'),
    # 1–6.5 bút vẽ bốn cạnh lần lượt; 6.5–9 tờ giấy hiện ra có lưới; 7 mũi tên và bốn góc sáng lên
    (12.0, 'rule',
     'Luật dán rất đơn giản: hai cạnh cùng chữ thì dán vào nhau, sao cho mũi tên trùng chiều. '
     'Đọc vòng quanh hình vuông, ta được từ biên a, b, a nghịch đảo, b nghịch đảo.'),
    # 13–16.4 hai cạnh b sáng lên; 17–21 hai cạnh a sáng lên; 13 dòng từ biên hiện ở dưới
    (22.0, 'cylinder',
     'Dán hai cạnh b trước. Tờ giấy cuộn tròn lại, và ta được một hình trụ.'),
    # 24–36 tờ giấy cuộn; camera vòng ra sau thấy hai cạnh b khớp vào nhau
    (39.8, 'torus',
     'Vì là cao su, ta kéo ống dài ra. Rồi uốn cong ống, cho hai vòng tròn a gặp nhau. '
     'Dán lại, ta được mặt xuyến.'),
    # 40–46.5 ống dài ra; 45.5–57 trục ống uốn thành đường tròn, hai đầu khép lại
    (57.8, 'euler',
     'Để ý bốn góc của tờ giấy: chúng dồn lại thành đúng một điểm. '
     'Một đỉnh, hai cạnh, một mặt, nên đặc trưng Euler bằng một trừ hai cộng một, tức là không.'),
    # 57.2 bốn chấm góc trùng nhau, vòng sáng toả ra; 58.2–62.4 lần lượt hiện V = 1, E = 2, F = 1, χ = 0
    (66.8, 'flip',
     'Giờ làm lại từ đầu, nhưng đổi chiều mũi tên ở một cạnh a. '
     'Dán b như cũ thì vẫn được hình trụ, nhưng hai vòng tròn ở hai đầu bây giờ chạy ngược chiều nhau.'),
    # 66–73 mặt xuyến mở ngược về tờ giấy; 72.6 mũi tên cạnh trên chớp đỏ và đảo chiều; 75–82 cuộn lại thành hình trụ
    (86.4, 'klein',
     'Muốn dán hai vòng ngược chiều, ống phải vòng lại và luồn xuyên qua thành của chính nó. '
     'Kết quả là chai Klein. Trong không gian ba chiều nó buộc phải tự cắt, còn trong bốn chiều thì không cần.'),
    # 86–88 hình trụ mờ đi; 86.5–99 nét bút trắng quét dọc chai, đi qua thành chai; 99 hai vòng gặp nhau, mũi tên đỏ ngược chiều
    (100.8, 'orientation',
     'Thử đi dọc chai một vòng, tay cầm một mũi tên chỉ ra ngoài mặt. '
     'Khi quay về đúng chỗ cũ, mũi tên lại chỉ vào trong. Vậy chai Klein không định hướng được.'),
    # 101.2–108.2 chấm và mũi tên pháp tuyến chạy dọc đường xanh; mũi tên mờ ở điểm xuất phát để so sánh; 108.3 chớp đỏ
    (112.4, 'classify',
     'Định lý phân loại mặt nói rằng: một mặt đóng chỉ cần biết hai điều, có định hướng được không, và đặc trưng Euler bằng bao nhiêu. '
     'Mặt cầu, mặt xuyến, mặt hai lỗ, chai Klein, mỗi mặt một cặp số riêng. '
     'Đố bạn: hình vuông với từ biên a, b, a, b sẽ cho ra mặt nào?'),
    # 112.4–117.2 bốn mặt S², T², Σ₂, K lần lượt hiện và xoay; 126–132.5 các công thức χ; 136 câu đố
]

CAPTION = ('Dán hình vuông: a b a⁻¹ b⁻¹ cho mặt xuyến (χ = 0, định hướng được), a b a b⁻¹ cho chai Klein '
           '(χ = 0, không định hướng được). Định lý phân loại: mặt đóng xác định bởi tính định hướng và χ.')
