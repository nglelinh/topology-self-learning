"""Lời dẫn tiếng Việt cho reel covering_helix.py (public/videos/reels/covering-helix-lifting_vi.mp4, 150 giây).

Bản phát hành đầu tiên: video im lặng, chưa thu lời. Khi thu (Gemini TTS, giọng Algenib), mỗi đoạn phải đọc xong
trước mốc của đoạn sau; nếu dài hơn thì kéo dài cảnh trong covering_helix.py rồi render lại, không tăng tốc giọng.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên (chỉ phần được đọc).
Mỗi câu ứng với một thay đổi hình trên màn hình (ghi ở chú thích ngay dưới).
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, 'hook',
     'Hãy tưởng tượng một chiếc lò xo dài vô tận, dựng đứng trên một vòng tròn. '
     'Đèn chiếu từ trên xuống, bóng của lò xo rơi đúng lên vòng tròn.'),
    # 0.4–3 vòng tròn đáy được vẽ; 1.5–11.5 bút vẽ lò xo từ dưới lên, bóng đầu bút chạy vòng quanh đáy năm lần
    (14.0, 'projection',
     'Phép chiếu này là ánh xạ p từ đường thẳng thực xuống vòng tròn: t đi tới điểm cos hai pi t, sin hai pi t. '
     'Nhìn ngang mới thấy: phía trên mỗi điểm của vòng tròn có vô số điểm, mỗi tầng một điểm, đánh số bằng các số nguyên.'),
    # 14–20 camera hạ xuống nhìn ngang; 20.5–29.6 năm chấm trên cùng một thớ, nhãn −2 … 2
    (30.0, 'evenly',
     'Lấy một cung nhỏ U trên vòng tròn. Phần lò xo nằm phía trên U gồm nhiều mảnh rời nhau. '
     'Mỗi mảnh chiếu xuống vừa khít lên U. Đó chính là định nghĩa ánh xạ phủ: lân cận được phủ đều.'),
    # 30.5 cung U chuyển vàng; 32–35.2 lần lượt năm mảnh trên lò xo sáng vàng; 40.5–49.6 các đường thẳng đứng nối mảnh với U
    (50.0, 'lifting',
     'Bây giờ cho một điểm chạy một vòng dưới đáy. Bóng của nó trên lò xo, gọi là đường nâng, leo lên đúng một tầng. '
     'Chạy hai vòng thì leo hai tầng. '
     'Còn nếu đi một đoạn rồi quay lại, đường nâng cũng quay về đúng chỗ xuất phát.'),
    # 52–59.5 điểm xanh chạy một vòng, đoạn lò xo từ tầng 0 tới tầng 1 sáng xanh; 61–69 chạy hai vòng (hồng);
    # 70.5–79 đi ba phần tư vòng rồi quay lại (xanh lá)
    (80.2, 'homotopy',
     'Thử bóp méo đường đi, cho nó lúc tiến lúc lùi, nhưng giữ nguyên hai đầu. '
     'Đường nâng thay đổi theo, nhưng điểm cuối vẫn nằm ở tầng một. '
     'Vậy số tầng leo được chính là số vòng quấn, và nhóm cơ bản của vòng tròn là nhóm các số nguyên.'),
    # 81–99 điểm vàng chạy theo đường nâng bị biến dạng; đồ thị tầng theo thời gian ở dưới uốn lượn, điểm cuối (1, 1) đứng yên
    (100.2, 'deck',
     'Dịch cả chiếc lò xo lên một tầng. Hình dạng không đổi, bóng dưới đáy cũng không đổi. '
     'Những phép dịch như vậy gọi là phép biến đổi phủ, và chúng tạo thành nhóm số nguyên.'),
    # 100.4 lò xo tô màu theo tầng; 102–107.5 và 110.5–115.5 các dải màu trượt lên một tầng, hình giữ nguyên
    (118.0, 'triple',
     'Giờ chỉ giữ lại ba vòng lò xo và nối hai đầu với nhau. Ta được một đường cong khép kín quấn ba vòng: phủ ba lá, z đi tới z mũ ba. '
     'Phía trên mỗi điểm dưới đáy bây giờ có đúng ba điểm.'),
    # 118–121 lò xo ngắn lại còn ba vòng; 121–128 hai đầu cong lại và khép kín; 129+ ba chấm vàng chạy theo một chấm dưới đáy
    (138.0, 'summary',
     'Tóm lại: đường thẳng thực phủ vòng tròn như một chiếc lò xo. Đường đi nào cũng nâng lên được, và chỉ có một cách khi đã chọn điểm đầu. '
     'Đố bạn: phủ ba lá vừa rồi có bao nhiêu phép biến đổi phủ? Trả lời ở phần bình luận nhé.'),
    # 139, 141, 143 ba dòng tóm tắt; 145.5 câu đố; đường cong phủ 3 lá xoay chậm
]

CAPTION = ('Ánh xạ phủ p: R → S¹ (lò xo trên vòng tròn): lân cận phủ đều, nâng đường đi, nâng đồng luân '
           '⇒ π₁(S¹) ≅ Z; phép biến đổi phủ là các phép dịch tầng; phủ 3 lá z ↦ z³.')
