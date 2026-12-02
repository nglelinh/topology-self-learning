# Reel Manim cho khoá Tô-pô (1080x1920, 30 fps, nền tối)

Nguồn của các mục `### Video ngắn` trong bài học. Video nằm ở `public/videos/reels/<slug>_vi.mp4`.
Chỉ render trên máy dựng của Linh (môi trường `~/teaching/.venv-manim`, Manim CE 0.22). Máy không có
`dvisvgm`/LaTeX và không có font DejaVu: mọi chữ dùng `Text` với Arial / Times New Roman, không dùng `MathTex`.

## Mô-đun hiệu ứng
- `fx_glow.py`: bản sao từ `math-enthusiast/manim/reels` (bút phát sáng, vệt sao chổi, chớp đồng bộ, bảng màu phổ).
- `fx3d.py`: lớp 3D tự chiếu (2.5D) học theo reel "One knot, three shadows":
  `OrthoCam` + `cam_at` (camera trực giao bay mượt tới các mặt xy / xz / yz, `VIEWS`),
  `CornerBox` (ba tường màu có lưới + `shadow()` chiếu vuông góc lên tường),
  `tube()` (ống 3D có bóng đổ, sắp theo độ sâu nên chỗ trên/dưới luôn đúng; kiểu `diagram` vẽ sơ đồ nút có khe hở),
  `crossings()` / `arcs_from_crossings()` (giao điểm của hình chiếu, cung của sơ đồ), `CompGraph` (đồ thị x(t), y(t), z(t)
  trong HUD), `captions()`, `ring_pulse()`, `min_self_distance()` (kiểm tra biến dạng không tự cắt), `TimelineScene`.
  Không dùng `ThreeDScene`/`Surface`: với Cairo, Surface dạng ống vừa chậm vừa sai thứ tự sâu ở chỗ giao, còn OpenGL thì
  khó khoá HUD khi render headless. Tự chiếu bằng numpy nhanh (~5 khung/giây/tiến trình ở 1080x1920) và ổn định.
- `fxsdf.py`: mặt cong đặc dựng bằng ray marching (numpy) trên hàm khoảng cách có dấu (SDF), đi kèm `OrthoCam`:
  `render_sdf()` (đèn chính + đèn phụ + viền fresnel + che khuất AO, trả ảnh RGBA và bản đồ độ sâu), `sdf_image()`,
  `visible_mask()` (vòng sáng vẽ sau mặt bị che đúng), các SDF cơ bản `sd_round_cyl`, `sd_torus_y`, `sd_sphere`, `smin`, `smax`.
  Dùng cho biến hình mặt kín mượt (cốc → xuyến) mà lưới đa giác Cairo không vẽ nổi; ~1–2 khung/giây/tiến trình.
- `fxmesh.py`: mặt tham số (u, v) dựng bằng splat điểm + z-buffer (numpy), hai mặt hai màu (mặt không định hướng
  được lộ chỗ đổi màu), lưới mờ để thấy tờ giấy bị kéo giãn; trả ảnh + bản đồ độ sâu như `fxsdf` để vẽ cạnh/mũi tên có che khuất.
- Mọi thứ là hàm của thời gian T: `FX_T=40 manim -s -qh file.py Scene` dựng đúng một khung để xem trước,
  `FX_RANGE=86,120` chỉ render một đoạn.

## Render + nén
    ./render_parallel.sh knot_trefoil.py KnotTrefoil 165 6 knot-trefoil-shadows

Script chia thời gian thành 6 đoạn, render song song (`manim -qh --frame_rate 30`, mỗi đoạn một `--media_dir` riêng),
nối bằng `ffmpeg -f concat -c copy`, rồi nén:

    ffmpeg -i full.mp4 -vf "format=gbrp,split[a][b];[b]gblur=sigma=14[bl];[a][bl]blend=all_mode=screen:all_opacity=0.30,noise=alls=3:allf=u,format=yuv420p" \
      -c:v libx264 -crf 22 -preset slow -pix_fmt yuv420p -r 30 -movflags +faststart -an public/videos/reels/<slug>_vi.mp4

(Chống banding: nền gradient dựng đủ 1080x1920 có dither ±1 mức trong `fx3d.background()`, thêm hạt nhiễu tĩnh nhẹ và crf 22. Video nặng hơn khoảng 1.5 lần.) Bản phát hành đầu tiên im lặng; lời dẫn tiếng Việt kèm mốc thời gian
nằm trong `vo_scripts_<tên>.py`, thu sau bằng Gemini TTS theo skill course-manim-voice.

`_sheet.sh out.png a.png b.png ...` ghép nhanh các khung xem trước thành lưới 3 cột.

| scene file | class | slug | bài |
|---|---|---|---|
| knot_trefoil.py | KnotTrefoil | knot-trefoil-shadows | 08.04 Lý thuyết nút |
| coffee_donut.py | CoffeeDonut | coffee-donut-morph | 09.01 Cốc cà phê và bánh donut |
| gluing_surfaces.py | GluingSurfaces | gluing-square-surfaces | 05.01 Phân loại mặt (dán hình vuông) |
| covering_helix.py | CoveringHelix | covering-helix-lifting | 06.03 Không gian phủ |

## Bộ reel ngắn `topo_studio.py` (đã có từ trước, engine riêng)

Bộ video dọc 9:16 (`1080×1920`, 30fps) dựng bằng engine `topo_studio.py` (nền không gian sâu `#050508` có sao mờ, tiêu đề `Noto Serif` chuyển sắc, khung chiếu lưới phát sáng, ống 3D sắp xếp độ sâu cắt trên/dưới rõ nét, và 3 đồ thị sóng tham số đồng bộ phía dưới).

| File | Scene | Video | Thời lượng | Bài học (VI) |
|---|---|---|---|---|
| `topo_0103_homeomorphism_morph.py` | `HomeomorphismMorph` | `public/videos/reels/topo-0103-homeomorphism-morph.mp4` | 16.0s | `contents/vi/chapter01/_posts/2025-01-02-01_03_Continuous_Functions_Homeomorphisms.md` |
| `topo_0804_trefoil_three_shadows.py` | `TrefoilThreeShadows` | `public/videos/reels/topo-0804-trefoil-three-shadows.mp4` | 25.6s | `contents/vi/chapter08/_posts/2025-01-09-08_04_Knot_Theory.md`, `contents/vi/chapter09/_posts/2025-01-10-09_06_DNA_Knot_Theory.md` |
| `topo_0903_mobius_one_side.py` | `MobiusOneSide` | `public/videos/reels/topo-0903-mobius-one-side.mp4` | 15.0s | `contents/vi/chapter09/_posts/2025-01-10-09_03_Mobius_Strip.md` |
