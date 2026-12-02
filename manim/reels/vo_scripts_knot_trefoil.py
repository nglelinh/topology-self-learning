"""Lời dẫn tiếng Việt cho reel knot_trefoil.py (public/videos/reels/knot-trefoil-shadows_vi.mp4, 165 giây).

Bản phát hành đầu tiên: video im lặng, chưa thu lời. Khi thu (Gemini TTS, giọng Algenib), mỗi đoạn phải đọc xong
trước mốc của đoạn sau; nếu dài hơn thì kéo dài cảnh trong knot_trefoil.py rồi render lại, không tăng tốc giọng.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên (chỉ phần được đọc).
Mỗi câu ứng với một thay đổi hình trên màn hình (ghi ở chú thích ngay dưới).
"""

# (start_sec, scene_key, narration)
BEATS = [
    (0.5, 'hook',
     'Đây là một sợi dây khép kín, được thắt một nút. '
     'Mình chiếu đèn từ ba phía, và trên ba bức tường hiện ra ba cái bóng. '
     'Câu hỏi là: chỉ nhìn bóng thôi, mình có biết sợi dây bị thắt nút hay không?'),
    # 0–1.5 hộp ba tường hiện ra; 1.5–13.5 bút vẽ ống, ba bóng lớn dần, đồ thị x, y, z chạy theo; 13.5 chớp ở điểm đầu
    (16.0, 'orbit',
     'Thử nhìn từ trên xuống. Bóng trên sàn có ba chỗ tự cắt. '
     'Nhìn từ phía trước, bóng lại khác hẳn. '
     'Nhìn từ bên cạnh, lại thêm một hình khác nữa. '
     'Cùng một sợi dây, mà mỗi hướng cho một cái bóng.'),
    # 16–19 bay lên mặt xy; 22–25 sang mặt xz; 27.5–30.5 sang mặt yz; 33–36 về góc nhìn ban đầu
    (36.5, 'diagram',
     'Các nhà toán học chọn một cái bóng, rồi ghi thêm một thông tin: ở mỗi giao điểm, nhánh nào nằm trên, nhánh nào nằm dưới. '
     'Nhánh nằm dưới thì vẽ ngắt quãng. '
     'Hình này gọi là sơ đồ nút. Nút ba lá có một sơ đồ với ba giao điểm.'),
    # 36–39 về mặt xy; 40.5, 42, 43.5 chớp và đánh số ba giao điểm; 47–49 ống chuyển thành sơ đồ có khe hở; 56–58 trở lại ống
    (58.5, 'same_shadow',
     'Nhưng chỉ có cái bóng thì chưa đủ. '
     'Giữ nguyên cái bóng, mình đổi trên với dưới ở hai giao điểm. '
     'Nhìn nghiêng, đây là một sợi dây khác hẳn: nó đi lên dần như cầu thang xoắn, rồi rơi thẳng xuống. '
     'Kéo nhẹ một chút, nó bung ra. '
     'Cuối cùng chỉ còn một vòng tròn. Vòng tròn này gọi là nút tầm thường.'),
    # 60.4 chớp đỏ ở hai giao điểm bị đổi; 63–67 nghiêng sang góc; 68–77.5 kéo bóng về vòng; 78–82 ép phẳng; 81–84.5 tròn lại
    (88.5, 'reidemeister',
     'Vậy khi nào hai sơ đồ là cùng một nút? '
     'Năm 1927, Reidemeister chỉ ra rằng chỉ cần ba kiểu bước. '
     'Bước một: thêm hoặc bỏ một vòng xoắn. '
     'Bước hai: kéo một sợi chồng lên sợi kia, hoặc tách chúng ra. '
     'Bước ba: trượt một sợi qua một giao điểm. '
     'Hai sơ đồ là cùng một nút khi và chỉ khi đi từ sơ đồ này sang sơ đồ kia được bằng các bước đó.'),
    # 89.5–99.5 R1 (vòng xoắn co lại rồi hiện lại); 99.5–109.5 R2 (hai giao điểm sinh ra rồi mất); 109.5–119.5 R3; 116 câu định lý
    (120.5, 'tricolor',
     'Để chứng minh nút ba lá không gỡ được, mình dùng một phép tô màu. '
     'Chia sơ đồ thành các cung: mỗi cung đi từ chỗ chui xuống này tới chỗ chui xuống tiếp theo. '
     'Nút ba lá có ba cung, mình tô ba màu khác nhau. '
     'Luật chơi: ở mỗi giao điểm, ba cung gặp nhau phải cùng một màu, hoặc ba màu khác nhau. '
     'Cả ba giao điểm đều thỏa.'),
    # 120–121.4 nút ba lá hiện lại; 122, 124, 126 tô lần lượt ba cung; 128.5, 130.5, 132.5 chớp xanh và dấu “3 màu ✓”
    (138.0, 'verdict',
     'Ba bước Reidemeister không làm mất tính chất tô được ba màu. '
     'Nhưng vòng tròn chỉ có một cung, nên chỉ tô được một màu. '
     'Vậy nút ba lá không bao giờ gỡ thành vòng tròn được.'),
    # 138–140.5 nút ba lá thu nhỏ sang trái, vòng tròn vàng hiện bên phải; 146 kết luận; 148–150 nút màu bay về góc nhìn 3D
    (150.5, 'outro',
     'Tóm lại: một cái bóng, cộng với thông tin trên dưới, là một sơ đồ nút. '
     'Đố bạn: nút số tám, có bốn giao điểm, có tô được ba màu không? Để lại đáp án ở phần bình luận nhé.'),
    # 150–165 nút màu quay chậm trong hộp, bóng màu trên tường; 151, 153, 155 ba dòng tóm tắt; 158 câu đố
]

CAPTION = ('Nút ba lá: một sợi dây, ba cái bóng. Sơ đồ nút = bóng + thông tin trên/dưới; '
           'ba bước Reidemeister (1927); tô 3 màu chứng minh nút ba lá khác vòng tròn. '
           'Tham số: r(t) = (sin t + 2 sin 2t, cos t − 2 cos 2t, −2 sin 3t).')
