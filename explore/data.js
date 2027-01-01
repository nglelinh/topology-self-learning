window.EXPLORE_CHAPTERS = {
  "01": {
    "vi": "Không gian Topo & Liên tục",
    "en": "Topological Spaces & Continuity"
  },
  "02": {
    "vi": "Liên thông, Compắc & Thương",
    "en": "Connectedness, Compactness & Quotient"
  },
  "03": {
    "vi": "Đồng luân, Nhóm cơ bản & Phủ",
    "en": "Homotopy, π₁ & Covering Spaces"
  }
};

window.EXPLORE_NODES = {
  "overview": {
    "id": "overview",
    "level": 1,
    "parent": null,
    "scene": "overview",
    "children": [
      "open-continuity",
      "compact-connected",
      "homotopy-pi1"
    ],
    "rel": [],
    "chapters": [
      "01",
      "02",
      "03"
    ],
    "title": {
      "vi": "Bản đồ Topo học (General → Algebraic)",
      "en": "Topology Concept Map"
    },
    "lead": {
      "vi": "Từ tập mở và đồng phôi đến tính compắc, không gian phủ và nhóm cơ bản $\\pi_1(X)$.",
      "en": "From open sets and homeomorphisms to compactness, covering spaces, and fundamental groups $\\pi_1(X)$."
    },
    "what": {
      "vi": "Topo học nghiên cứu những tính chất bền vững dưới phép biến dạng liên tục (kéo, uốn, không xé, không dán).",
      "en": "Topology studies properties invariant under continuous deformation (bending/stretching without tearing)."
    },
    "how": {
      "vi": "Dùng bất biến đại số để phân biệt hai không gian: $$X \\cong Y \\implies \\pi_1(X) \\cong \\pi_1(Y)$$",
      "en": "Algebraic invariants distinguish spaces: $$X \\cong Y \\implies \\pi_1(X) \\cong \\pi_1(Y)$$"
    },
    "why": {
      "vi": "Cung cấp nền tảng cho Giải tích, Hình học, TDA (Topological Data Analysis) và Lý thuyết dây.",
      "en": "Underpins Analysis, Geometry, Topological Data Analysis (TDA), and physics."
    },
    "specs": [
      [
        {
          "vi": "Bất biến",
          "en": "Invariants"
        },
        "Compact, Liên thông, Hausdorff, $\\pi_1(X)$"
      ],
      [
        {
          "vi": "Ví dụ kinh điển",
          "en": "Classic"
        },
        "$\\pi_1(S^1) \\cong \\mathbb{Z},\\ \\pi_1(T^2) \\cong \\mathbb{Z}^2$"
      ]
    ],
    "fact": {
      "vi": "Cốc cà phê và bánh donut (torus) đồng phôi với nhau vì đều có đúng 1 lỗ.",
      "en": "A coffee mug and a donut (torus) are homeomorphic — both have exactly one hole."
    }
  },
  "open-continuity": {
    "id": "open-continuity",
    "level": 2,
    "parent": "overview",
    "scene": "open-continuity",
    "children": [],
    "rel": [
      "compact-connected",
      "homotopy-pi1"
    ],
    "chapters": [
      "01"
    ],
    "title": {
      "vi": "Không gian Topo & Đồng phôi",
      "en": "Spaces, Continuity & Homeomorphism"
    },
    "lead": {
      "vi": "Thay thế khoảng cách $\\varepsilon\\text{--}\\delta$ bằng hệ tập mở $\\tau$ mở ra thế giới hình học mềm dẻo hơn.",
      "en": "Replacing metric $\\varepsilon\\text{--}\\delta$ with open sets $\\tau$ generalizes continuity everywhere."
    },
    "what": {
      "vi": "Hai không gian đồng phôi ($X \\cong Y$) có cấu trúc tập mở giống hệt nhau thông qua song ánh liên tục hai chiều.",
      "en": "Homeomorphic spaces share identical open-set structure via a bicontinuous bijection."
    },
    "how": {
      "vi": "Điều kiện liên tục topo: $$f: X \\to Y \\text{ liên tục} \\iff \\forall V \\in \\tau_Y,\\ f^{-1}(V) \\in \\tau_X$$",
      "en": "Topological continuity: $$f: X \\to Y \\text{ continuous} \\iff \\forall V \\in \\tau_Y,\\ f^{-1}(V) \\in \\tau_X$$"
    },
    "why": {
      "vi": "Cho phép làm việc với không gian hàm vô hạn chiều và không gian thương không cần metric.",
      "en": "Handles infinite-dimensional function spaces and quotients without a metric."
    },
    "specs": [
      [
        {
          "vi": "Tiên đề $\\tau$",
          "en": "Axioms"
        },
        "$\\varnothing, X \\in \\tau$; hợp tùy ý; giao hữu hạn"
      ],
      [
        {
          "vi": "Hausdorff ($T_2$)",
          "en": "Hausdorff"
        },
        "Tách 2 điểm bằng 2 tập mở rời nhau"
      ]
    ],
    "fact": {
      "vi": "Trong không gian Hausdorff, mọi dãy hội tụ đều có giới hạn duy nhất.",
      "en": "In Hausdorff spaces, every convergent sequence has a unique limit."
    }
  },
  "compact-connected": {
    "id": "compact-connected",
    "level": 2,
    "parent": "overview",
    "scene": "compact-connected",
    "children": [],
    "rel": [
      "open-continuity",
      "homotopy-pi1"
    ],
    "chapters": [
      "02"
    ],
    "title": {
      "vi": "Compắc, Liên thông & Thương",
      "en": "Compactness & Quotient Spaces"
    },
    "lead": {
      "vi": "Tính compắc là 'hữu hạn ảo' của topo học — giúp hàm liên tục luôn đạt cực trị.",
      "en": "Compactness acts as topological finiteness — forcing continuous functions to attain extrema."
    },
    "what": {
      "vi": "Không gian thương dán các cạnh hình vuông theo hướng để sinh ra trụ, dải Möbius, torus và mặt phẳng xạ ảnh.",
      "en": "Quotient spaces glue polygon edges to construct cylinders, Möbius bands, and tori."
    },
    "how": {
      "vi": "Trong $\\mathbb{R}^n$ (Heine–Borel): $$K \\text{ compắc} \\iff K \\text{ đóng và bị chặn}$$",
      "en": "Heine–Borel in $\\mathbb{R}^n$: $$K \\text{ compact} \\iff K \\text{ closed and bounded}$$"
    },
    "why": {
      "vi": "Là công cụ bảo chứng tồn tại nghiệm cực tiểu trong Giải tích và Tối ưu.",
      "en": "Guarantees existence of minimizers in Analysis and Optimization."
    },
    "specs": [
      [
        {
          "vi": "Liên thông",
          "en": "Connected"
        },
        "Không tách thành 2 tập mở rời rạc"
      ],
      [
        {
          "vi": "Định lý giá trị TB",
          "en": "IVT"
        },
        "Hệ quả trực tiếp của tính liên thông"
      ]
    ],
    "fact": {
      "vi": "Dải Möbius chỉ có đúng 1 mặt và 1 đường biên — một mặt không định hướng kinh điển.",
      "en": "The Möbius band has just one side and one boundary edge — non-orientable."
    }
  },
  "homotopy-pi1": {
    "id": "homotopy-pi1",
    "level": 2,
    "parent": "overview",
    "scene": "homotopy-pi1",
    "children": [],
    "rel": [
      "open-continuity",
      "compact-connected"
    ],
    "chapters": [
      "03"
    ],
    "title": {
      "vi": "Đồng luân, π₁ & Không gian phủ",
      "en": "Homotopy, π₁ & Covering Spaces"
    },
    "lead": {
      "vi": "Trải phẳng đường tròn $S^1$ thành đường xoắn ốc $\\mathbb{R}$ chứng minh ngay $\\pi_1(S^1) \\cong \\mathbb{Z}$.",
      "en": "Unrolling $S^1$ onto its universal cover $\\mathbb{R}$ proves $\\pi_1(S^1) \\cong \\mathbb{Z}$."
    },
    "what": {
      "vi": "Nhóm cơ bản $\\pi_1(X, x_0)$ tập hợp các lớp đồng luân của vòng lặp gốc $x_0$ với phép toán nối vòng.",
      "en": "The fundamental group collects homotopy classes of basepoint loops under concatenation."
    },
    "how": {
      "vi": "Ánh xạ phủ chuẩn từ $\\mathbb{R}$ xuống $S^1$: $$p(t) = e^{2\\pi i t} \\implies \\deg(\\gamma) \\in \\mathbb{Z}$$",
      "en": "Standard covering map $p: \\mathbb{R} \\to S^1$: $$p(t) = e^{2\\pi i t} \\implies \\deg(\\gamma) \\in \\mathbb{Z}$$"
    },
    "why": {
      "vi": "Chứng minh trực quan Định lý điểm bất động Brouwer và phân loại không gian.",
      "en": "Proves Brouwer's fixed-point theorem and classifies topological spaces."
    },
    "specs": [
      [
        {
          "vi": "Mặt cầu $S^2$",
          "en": "Sphere $S^2$"
        },
        "$\\pi_1(S^2) = 0$ (đơn liên)"
      ],
      [
        {
          "vi": "Mặt xuyến $T^2$",
          "en": "Torus $T^2$"
        },
        "$\\pi_1(T^2) \\cong \\mathbb{Z} \\times \\mathbb{Z}$"
      ]
    ],
    "fact": {
      "vi": "Vì $\\pi_1(S^2) = 0$ còn $\\pi_1(T^2) = \\mathbb{Z}^2$, mặt cầu và mặt xuyến KHÔNG BAO GIỜ đồng phôi.",
      "en": "Since $\\pi_1(S^2)=0 \\ne \\mathbb{Z}^2=\\pi_1(T^2)$, a sphere is never homeomorphic to a torus."
    }
  }
};
