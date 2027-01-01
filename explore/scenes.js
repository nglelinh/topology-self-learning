window.EXPLORE_SCENES = {};
(function () {
  const K = window.ExploreKit;

  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Topology \u2014 Geometry of Continuous Deformation" : "Topo h\u1ecdc \u2014 H\u00ecnh h\u1ecdc c\u1ee7a Bi\u1ebfn d\u1ea1ng li\u00ean t\u1ee5c", L === "en" ? "Click each pillar (\u2197) to inspect open sets, compactness, and \u03c0\u2081" : "B\u1ea5m t\u1eebng tr\u1ee5 c\u1ed9t (\u2197) \u0111\u1ec3 kh\u00e1m ph\u00e1 t\u1eadp m\u1edf, comp\u1eafc v\u00e0 nh\u00f3m c\u01a1 b\u1ea3n");
    const c1 = K.card(svg, 42, 102, 274, 466, {
      accent: "#10b981",
      badge: L === "en" ? "PILLAR 1 \u00b7 FOUNDATIONS" : "TR\u1ee4 C\u1ed8T 1 \u00b7 N\u1ec0N T\u1ea2NG",
      title: L === "en" ? "Spaces, Continuity & Homeomorphism" : "Kh\u00f4ng gian Topo & \u0110\u1ed3ng ph\u00f4i",
      sub: "Open sets \u00b7 Basis \u00b7 Hausdorff",
      formula: "f\u207b\u00b9(V) open \u2200 V open",
      targetId: "open-continuity", go: go
    });
    K.block(svg, "venn-sets", 66, 212, 104, 92, { label: "Open Sets", targetId: "open-continuity", go: go });
    K.block(svg, "limit-eps-delta", 188, 212, 104, 92, { label: "Metric \u2192 Topo", targetId: "open-continuity", go: go });
    K.block(svg, "manifold-torus", 94, 344, 170, 108, { label: "Homeo \u2245", targetId: "open-continuity", go: go });
    K.mathPill(svg, 179, 498, 224, "Homeomorphism: f, f\u207b\u00b9 continuous", { accent: "#10b981" });
    const c2 = K.card(svg, 343, 102, 274, 466, {
      accent: "#2563eb",
      badge: L === "en" ? "PILLAR 2 \u00b7 PROPERTIES" : "TR\u1ee4 C\u1ed8T 2 \u00b7 T\u00cdNH CH\u1ea4T",
      title: L === "en" ? "Compactness & Quotient Spaces" : "Comp\u1eafc, Li\u00ean th\u00f4ng & Th\u01b0\u01a1ng",
      sub: "Heine\u2013Borel \u00b7 Glue edges",
      formula: "Square / ~  \u2245  Torus T\u00b2",
      targetId: "compact-connected", go: go
    });
    K.block(svg, "convex-hull", 367, 212, 104, 92, { label: "Compact", targetId: "compact-connected", go: go });
    K.block(svg, "stokes-boundary", 489, 212, 104, 92, { label: "Glue Edges", targetId: "compact-connected", go: go });
    K.block(svg, "manifold-torus", 395, 344, 170, 108, { label: "Quotient T\u00b2", targetId: "compact-connected", go: go });
    K.mathPill(svg, 480, 498, 224, "Finite subcover property", { accent: "#2563eb" });
    const c3 = K.card(svg, 644, 102, 274, 466, {
      accent: "#7c3aed",
      badge: L === "en" ? "PILLAR 3 \u00b7 ALGEBRAIC" : "TR\u1ee4 C\u1ed8T 3 \u00b7 \u0110\u1ea0I S\u1ed0",
      title: L === "en" ? "Homotopy, \u03c0\u2081 & Covering Spaces" : "\u0110\u1ed3ng lu\u00e2n, \u03c0\u2081 & Kh\u00f4ng gian ph\u1ee7",
      sub: "Loops \u00b7 Winding \u00b7 Lift",
      formula: "\u03c0\u2081(S\u00b9) \u2245 \u2124",
      targetId: "homotopy-pi1", go: go
    });
    K.block(svg, "complex-plane", 668, 212, 104, 92, { label: "Loops in S\u00b9", targetId: "homotopy-pi1", go: go });
    K.block(svg, "manifold-torus", 790, 212, 104, 92, { label: "\u03c0\u2081(T\u00b2)=\u2124\u00b2", targetId: "homotopy-pi1", go: go });
    K.block(svg, "graph-network", 696, 344, 170, 108, { label: "Cover Lift", targetId: "homotopy-pi1", go: go });
    K.mathPill(svg, 781, 498, 224, "Universal cover p: \u211d \u2192 S\u00b9", { accent: "#7c3aed" });
    K.connector(svg, [[316, 330], [343, 330]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[617, 330], [644, 330]], { arrow: true, flow: true, color: "#2563eb" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Tập mở & Liên tục",
                  "en": "Open Sets"
            },
            "desc": {
                  "vi": "Định nghĩa liên tục thuần túy qua nghịch ảnh tập mở.",
                  "en": "Defines continuity purely via preimages of open sets."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Compắc & Liên thông",
                  "en": "Compactness"
            },
            "desc": {
                  "vi": "Mọi phủ mở có phủ con hữu hạn — tổng quát hóa đóng & bị chặn.",
                  "en": "Every open cover has a finite subcover."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Nhóm cơ bản π₁",
                  "en": "Fundamental Group"
            },
            "desc": {
                  "vi": "Đếm các vòng lặp không thể co về một điểm để nhận diện lỗ.",
                  "en": "Counts non-contractible loops to detect topological holes."
            }
      }
];
    const groups = [c1, c2, c3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["open-continuity"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Spaces, Continuity & Homeomorphism" : "Kh\u00f4ng gian Topo & \u0110\u1ed3ng ph\u00f4i", L === "en" ? "Abstracting neighborhoods from metric spaces to open sets" : "Tr\u1eebu t\u01b0\u1ee3ng h\u00f3a kh\u00e1i ni\u1ec7m l\u00e2n c\u1eadn t\u1eeb kh\u00f4ng gian metric sang t\u1eadp m\u1edf");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Metric \u2192 Open" : "T\u1eeb \u03b5\u2013\u03b4 \u0111\u1ebfn T\u1eadp m\u1edf",
      sub: "Kh\u00e1i qu\u00e1t h\u00f3a",
      formula: "B_\u03b5(x) \u2208 \u03c4"
    });
    K.block(svg, "limit-eps-delta", 102, 256, 140, 118, { label: "Neighborhood" });
    K.mathPill(svg, 172, 428, 208, "Open balls", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Topology \u03c4" : "H\u1ec7 topo \u03c4",
      sub: "H\u1ee3p & giao h\u1eefu h\u1ea1n",
      formula: "\u22c3 U_\u03b1 \u2208 \u03c4"
    });
    K.block(svg, "venn-sets", 410, 256, 140, 118, { label: "Open Sets" });
    K.mathPill(svg, 480, 428, 208, "Continuous preimage", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Homeomorphism" : "\u0110\u1ed3ng ph\u00f4i",
      sub: "T\u01b0\u01a1ng \u0111\u01b0\u01a1ng topo",
      formula: "X \u2245 Y"
    });
    K.block(svg, "manifold-torus", 718, 256, 140, 118, { label: "Mug \u2245 Torus" });
    K.mathPill(svg, 788, 428, 208, "No tear / glue", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Topology = collection \u03c4 closed under \u22c3 and finite \u22c2", { accent: "#10b981" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Lân cận",
                  "en": "Neighborhood"
            },
            "desc": {
                  "vi": "Chỉ giữ thông tin 'gần nhau' thay vì con số khoảng cách tuyệt đối.",
                  "en": "Keeps closeness information without rigid distances."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Tập mở",
                  "en": "Open Sets"
            },
            "desc": {
                  "vi": "Mọi hàm liên tục bảo toàn nghịch ảnh của tập mở.",
                  "en": "Continuous maps pull open sets back to open sets."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Đồng phôi",
                  "en": "Homeomorphism"
            },
            "desc": {
                  "vi": "Phân loại các vật thể theo bản chất cấu trúc mềm dẻo.",
                  "en": "Classifies shapes up to flexible continuous equivalence."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["compact-connected"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Compactness & Quotient Spaces" : "Comp\u1eafc, Li\u00ean th\u00f4ng & Th\u01b0\u01a1ng", L === "en" ? "Building tori, M\u00f6bius bands, and Klein bottles by gluing edges" : "X\u00e2y d\u1ef1ng m\u1eb7t xuy\u1ebfn, d\u1ea3i M\u00f6bius v\u00e0 chai Klein b\u1eb1ng c\u00e1ch d\u00e1n bi\u00ean");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Compactness" : "T\u00ednh comp\u1eafc",
      sub: "Ph\u1ee7 con h\u1eefu h\u1ea1n",
      formula: "K \u2282 \u22c3\u1d62\u208c\u2081\u207f U\u1d62"
    });
    K.block(svg, "convex-hull", 102, 256, 140, 118, { label: "Compact" });
    K.mathPill(svg, 172, 428, 208, "Extreme value thm", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Gluing Map" : "D\u00e1n bi\u00ean",
      sub: "Quan h\u1ec7 t\u01b0\u01a1ng \u0111\u01b0\u01a1ng ~",
      formula: "X / ~"
    });
    K.block(svg, "stokes-boundary", 410, 256, 140, 118, { label: "Quotient ~" });
    K.mathPill(svg, 480, 428, 208, "Identify edges", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Torus / M\u00f6bius" : "M\u1eb7t xuy\u1ebfn T\u00b2",
      sub: "D\u00e1n 2 c\u1eb7p c\u1ea1nh",
      formula: "S\u00b9 \u00d7 S\u00b9"
    });
    K.block(svg, "manifold-torus", 718, 256, 140, 118, { label: "Torus T\u00b2" });
    K.mathPill(svg, 788, 428, 208, "Product space", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Continuous image of compact is compact", { accent: "#2563eb" });
    const steps = [
      {
            "ch": "02",
            "title": {
                  "vi": "Compắc",
                  "en": "Compact"
            },
            "desc": {
                  "vi": "Mọi phủ mở vô hạn đều rút gọn được về hữu hạn mảnh.",
                  "en": "Every infinite open cover reduces to finitely many pieces."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Thương",
                  "en": "Quotient"
            },
            "desc": {
                  "vi": "Dán hai cạnh đối diện cùng chiều tạo ống trụ, ngược chiều tạo Möbius.",
                  "en": "Matching edge arrows yields cylinders; reversed yields Möbius."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Tích",
                  "en": "Product"
            },
            "desc": {
                  "vi": "Dán nốt hai vòng tròn biên của ống trụ sinh ra mặt xuyến $T^2$.",
                  "en": "Gluing the cylinder ends closes it into the torus $T^2$."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["homotopy-pi1"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Homotopy, \u03c0\u2081 & Covering Spaces" : "\u0110\u1ed3ng lu\u00e2n, \u03c0\u2081 & Kh\u00f4ng gian ph\u1ee7", L === "en" ? "Functorially turning shapes into algebraic groups via loop winding" : "D\u1ef1ng h\u00e0m t\u1eed chuy\u1ec3n b\u00e0i to\u00e1n h\u00ecnh h\u1ecdc sang nh\u00f3m \u0111\u1ea1i s\u1ed1 d\u1ec5 ph\u00e2n bi\u1ec7t");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Loops" : "V\u00f2ng l\u1eb7p \u0111\u1ed3ng lu\u00e2n",
      sub: "N\u1ed1i & ngh\u1ecbch \u0111\u1ea3o",
      formula: "[\u03b1] \u00b7 [\u03b2] = [\u03b1*\u03b2]"
    });
    K.block(svg, "complex-plane", 102, 256, 140, 118, { label: "Loops S\u00b9" });
    K.mathPill(svg, 172, 428, 208, "Group structure", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Covering Lift" : "N\u00e2ng \u0111\u01b0\u1eddng ph\u1ee7",
      sub: "Unrolling \u211d \u2192 S\u00b9",
      formula: "p(t) = e^{2\u03c0it}"
    });
    K.block(svg, "graph-network", 410, 256, 140, 118, { label: "Cover p" });
    K.mathPill(svg, 480, 428, 208, "Unique lift", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Invariant \u03c0\u2081" : "B\u1ea5t bi\u1ebfn \u03c0\u2081",
      sub: "S\u1ed1 v\u00f2ng qu\u1ea5n",
      formula: "\u03c0\u2081(S\u00b9) \u2245 \u2124"
    });
    K.block(svg, "manifold-torus", 718, 256, 140, 118, { label: "\u03c0\u2081(T\u00b2)=\u2124\u00b2" });
    K.mathPill(svg, 788, 428, 208, "Distinguish spaces", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Unroll circle S\u00b9 \u2192 helix \u2192 real line \u211d", { accent: "#7c3aed" });
    const steps = [
      {
            "ch": "03",
            "title": {
                  "vi": "Vòng lặp",
                  "en": "Loops"
            },
            "desc": {
                  "vi": "Hai vòng đồng luân nếu biến đổi liên tục được sang nhau.",
                  "en": "Two loops match if one continuously deforms into the other."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Phủ & Nâng",
                  "en": "Lifting"
            },
            "desc": {
                  "vi": "Mỗi vòng dưới $S^1$ nâng lên đường xoắn kết thúc tại số nguyên $n$.",
                  "en": "Each loop lifts to a path ending at its winding integer $n$."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Phân biệt",
                  "en": "Classify"
            },
            "desc": {
                  "vi": "Nếu hai nhóm đại số khác nhau thì hai không gian chắc chắn khác nhau.",
                  "en": "Non-isomorphic fundamental groups prove spaces are distinct."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.CourseExplorer.init({
    storageKey: "topo-explore-lang",
    brand: { vi: "Kh\u00e1m ph\u00e1 Topo h\u1ecdc", en: "Topology Explorer" },
    docTitle: { vi: "Kh\u00e1m ph\u00e1 Topo h\u1ecdc \u2014 Interactive Explorer", en: "Topology Explorer \u2014 Interactive Concept Map" },
    rootId: "overview"
  });
})();
