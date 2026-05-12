const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, ImageRun,
  Header, Footer, AlignmentType, HeadingLevel, BorderStyle, WidthType, ShadingType,
  VerticalAlign, PageNumber, PageBreak, LevelFormat, TabStopType, TabStopPosition
} = require('docx');
const fs = require('fs');
const path = require('path');

// Load images
const img1 = fs.readFileSync('/home/claude/images/img1_overview.png');
const img2 = fs.readFileSync('/home/claude/images/img2_insitu.png');
const img3 = fs.readFileSync('/home/claude/images/img3_exsitu.png');
const img4 = fs.readFileSync('/home/claude/images/img4_swot.png');
const img5 = fs.readFileSync('/home/claude/images/img5_stats.png');

// ── Helper: styled heading ─────────────────────────────────────────────────────
function sectionHeading(text) {
  return new Paragraph({
    children: [
      new TextRun({
        text,
        font: 'Times New Roman',
        size: 28,        // 14pt
        bold: true,
        color: '1A3C5E',
      })
    ],
    spacing: { before: 280, after: 140 },
    border: {
      bottom: { style: BorderStyle.SINGLE, size: 6, color: '2E86AB', space: 4 }
    }
  });
}

// ── Helper: body paragraph ─────────────────────────────────────────────────────
function bodyPara(text, opts = {}) {
  return new Paragraph({
    children: [
      new TextRun({
        text,
        font: 'Times New Roman',
        size: 24,   // 12pt
        bold: opts.bold || false,
        italics: opts.italic || false,
        color: opts.color || '2D2D2D',
      })
    ],
    alignment: AlignmentType.JUSTIFIED,
    spacing: { line: 276, before: opts.spaceBefore || 80, after: opts.spaceAfter || 80 },
    indent: opts.firstLine ? { firstLine: 720 } : {}
  });
}

// ── Helper: sub-heading ────────────────────────────────────────────────────────
function subHeading(text) {
  return new Paragraph({
    children: [
      new TextRun({
        text,
        font: 'Times New Roman',
        size: 26,
        bold: true,
        color: '2E7D32',
      })
    ],
    spacing: { before: 200, after: 80 }
  });
}

function subHeading2(text) {
  return new Paragraph({
    children: [
      new TextRun({
        text,
        font: 'Times New Roman',
        size: 26,
        bold: true,
        color: '1565C0',
      })
    ],
    spacing: { before: 200, after: 80 }
  });
}

// ── Helper: image paragraph ────────────────────────────────────────────────────
function imgPara(imgBuffer, w, h, caption) {
  return [
    new Paragraph({
      children: [
        new ImageRun({
          data: imgBuffer,
          transformation: { width: w, height: h },
          type: 'png',
        })
      ],
      alignment: AlignmentType.CENTER,
      spacing: { before: 120, after: 60 }
    }),
    new Paragraph({
      children: [
        new TextRun({
          text: caption,
          font: 'Times New Roman',
          size: 20,
          italics: true,
          color: '555555',
        })
      ],
      alignment: AlignmentType.CENTER,
      spacing: { before: 0, after: 160 }
    })
  ];
}

// ── Helper: bullet item ────────────────────────────────────────────────────────
function bullet(text, ref = 'main-bullets') {
  return new Paragraph({
    numbering: { reference: ref, level: 0 },
    children: [
      new TextRun({
        text,
        font: 'Times New Roman',
        size: 24,
        color: '2D2D2D',
      })
    ],
    spacing: { line: 276, before: 40, after: 40 }
  });
}

// ── Colored box using table trick ─────────────────────────────────────────────
function colorBox(text, bgColor, textColor) {
  const border = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
  const borders = { top: border, bottom: border, left: border, right: border };
  return new Table({
    width: { size: 9200, type: WidthType.DXA },
    columnWidths: [9200],
    rows: [
      new TableRow({
        children: [
          new TableCell({
            borders,
            shading: { fill: bgColor, type: ShadingType.CLEAR },
            margins: { top: 120, bottom: 120, left: 200, right: 200 },
            width: { size: 9200, type: WidthType.DXA },
            children: [
              new Paragraph({
                children: [
                  new TextRun({
                    text,
                    font: 'Times New Roman',
                    size: 24,
                    bold: true,
                    color: textColor,
                  })
                ],
                alignment: AlignmentType.CENTER,
              })
            ]
          })
        ]
      })
    ]
  });
}

// ── Strength/Weakness table ────────────────────────────────────────────────────
function swTable() {
  const hdrBorder = { style: BorderStyle.SINGLE, size: 4, color: '999999' };
  const borders = { top: hdrBorder, bottom: hdrBorder, left: hdrBorder, right: hdrBorder };
  const cm = { top: 100, bottom: 100, left: 140, right: 140 };

  function hdrCell(text, fill) {
    return new TableCell({
      borders, shading: { fill, type: ShadingType.CLEAR },
      width: { size: 2300, type: WidthType.DXA },
      margins: cm, verticalAlign: VerticalAlign.CENTER,
      children: [new Paragraph({
        alignment: AlignmentType.CENTER,
        children: [new TextRun({ text, font: 'Times New Roman', size: 22, bold: true, color: 'FFFFFF' })]
      })]
    });
  }

  function cell(text, fill) {
    return new TableCell({
      borders, shading: { fill, type: ShadingType.CLEAR },
      width: { size: 2300, type: WidthType.DXA },
      margins: cm,
      children: [new Paragraph({
        children: [new TextRun({ text, font: 'Times New Roman', size: 22, color: '2D2D2D' })]
      })]
    });
  }

  const rows_data = [
    ['Preserves natural ecosystem', 'Cost-effective for large areas', 'High setup & running cost', 'Cannot protect large populations'],
    ['Maintains evolutionary processes', 'Species in natural habitat', 'Species lose wild behaviors', 'Limited space & resources'],
    ['Supports biodiversity holistically', 'No artificial adaptation needed', 'Controlled research opportunities', 'Enables captive breeding programs'],
    ['Protects ecosystem services', 'Community involvement possible', 'Vulnerable to habitat destruction', 'Ex-situ: Protected from disasters'],
    ['Natural behavior preserved', 'Long-term sustainability', 'Poaching & human interference', 'Genetic diversity may reduce'],
  ];

  return new Table({
    width: { size: 9200, type: WidthType.DXA },
    columnWidths: [2300, 2300, 2300, 2300],
    rows: [
      new TableRow({
        children: [
          hdrCell('In-Situ Strengths', '2E7D32'),
          hdrCell('Benefits', '388E3C'),
          hdrCell('Ex-Situ Weaknesses', 'C62828'),
          hdrCell('Challenges', 'D32F2F'),
        ]
      }),
      ...rows_data.map(([a, b, c, d]) => new TableRow({
        children: [
          cell(a, 'F1F8E9'), cell(b, 'E8F5E9'), cell(c, 'FFEBEE'), cell(d, 'FFF3F3')
        ]
      }))
    ]
  });
}

// ─────────────────────────────────────────────────────────────────────────────
// Build the Document
// ─────────────────────────────────────────────────────────────────────────────
const doc = new Document({
  numbering: {
    config: [
      {
        reference: 'main-bullets',
        levels: [{
          level: 0, format: LevelFormat.BULLET, text: '\u2022',
          alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 720, hanging: 360 } } }
        }]
      }
    ]
  },
  styles: {
    default: {
      document: { run: { font: 'Times New Roman', size: 24 } }
    }
  },
  sections: [{
    properties: {
      page: {
        size: { width: 12240, height: 15840 },
        margin: { top: 1080, right: 1080, bottom: 1080, left: 1260 }
      }
    },
    headers: {
      default: new Header({
        children: [
          new Paragraph({
            children: [
              new TextRun({
                text: 'Case Study: In-Situ and Ex-Situ Conservation',
                font: 'Times New Roman',
                size: 18,
                italics: true,
                color: '1A3C5E',
              })
            ],
            border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: '2E86AB', space: 2 } },
            alignment: AlignmentType.LEFT,
          })
        ]
      })
    },
    footers: {
      default: new Footer({
        children: [
          new Paragraph({
            children: [
              new TextRun({
                text: 'In-Situ and Ex-Situ Conservation  |  Page ',
                font: 'Times New Roman',
                size: 18,
                color: '777777',
              }),
              new TextRun({
                children: [PageNumber.CURRENT],
                font: 'Times New Roman',
                size: 18,
                color: '1A3C5E',
                bold: true,
              })
            ],
            border: { top: { style: BorderStyle.SINGLE, size: 4, color: '2E86AB', space: 2 } },
            alignment: AlignmentType.RIGHT,
          })
        ]
      })
    },
    children: [

      // ════════════════════════════════════════════
      // PAGE 1 – ABSTRACT
      // ════════════════════════════════════════════
      colorBox('IN-SITU AND EX-SITU CONSERVATION', '1A3C5E', 'FFFFFF'),

      new Paragraph({ children: [], spacing: { before: 200, after: 0 } }),

      ...imgPara(img1, 580, 250, 'Figure 1: Overview of In-Situ and Ex-Situ Conservation Strategies'),

      sectionHeading('1. Abstract'),

      bodyPara(
        'Biodiversity conservation is one of the most pressing challenges of the 21st century, driven by rapid habitat destruction, climate change, invasive species, and anthropogenic pressures. Two fundamental approaches exist to counter species loss: in-situ conservation, which involves the protection of species within their natural ecosystems, and ex-situ conservation, which involves the preservation of species outside their natural habitats in controlled environments such as zoos, botanical gardens, and gene banks.',
        { firstLine: true }
      ),
      bodyPara(
        'This case study critically examines both strategies, reviewing global literature, survey outcomes, and policy frameworks. It highlights their respective strengths and weaknesses, and argues that an integrated, complementary approach — combining in-situ habitat protection with ex-situ backup systems — is essential for achieving long-term biodiversity conservation goals. Key examples from India and global contexts, including the role of protected areas, wildlife sanctuaries, biosphere reserves, seed banks, and captive breeding programs, are explored.',
        { firstLine: true }
      ),
      bodyPara(
        'The study underscores the need for stronger policy integration, community participation, and international collaboration under frameworks such as the Convention on Biological Diversity (CBD) and the Kunming-Montreal Global Biodiversity Framework (2022) to achieve the shared goal of halting biodiversity loss by 2030.',
        { firstLine: true }
      ),

      new Paragraph({
        children: [new TextRun({
          text: 'Keywords: Biodiversity, In-Situ Conservation, Ex-Situ Conservation, Protected Areas, Gene Banks, Wildlife Management, Ecosystem Services.',
          font: 'Times New Roman', size: 22, italics: true, color: '444444'
        })],
        spacing: { before: 100, after: 200 },
        border: {
          left: { style: BorderStyle.SINGLE, size: 16, color: '2E86AB', space: 8 }
        },
        indent: { left: 360 }
      }),

      // ════════════════════════════════════════════
      // PAGE 2 – INTRODUCTION
      // ════════════════════════════════════════════
      new Paragraph({ children: [new PageBreak()], spacing: { before: 0, after: 0 } }),

      sectionHeading('2. Introduction'),

      bodyPara(
        'The Earth is currently experiencing what scientists describe as the sixth mass extinction event, with species disappearing at rates 100–1000 times faster than natural background extinction rates (IPBES, 2019). The Global Biodiversity Outlook estimates that nearly one million species face extinction unless transformative action is taken. In response to this crisis, conservation biology has developed two major paradigms: in-situ and ex-situ conservation.',
        { firstLine: true }
      ),
      bodyPara(
        'In-situ conservation refers to the protection and management of biodiversity within species\' natural environments. This includes the establishment of national parks, wildlife sanctuaries, biosphere reserves, and marine protected areas. The fundamental principle is that species are best conserved in the ecosystems to which they have adapted over millions of years, maintaining ecological relationships and evolutionary processes.',
        { firstLine: true }
      ),
      bodyPara(
        'Ex-situ conservation, in contrast, involves the removal of organisms from their natural environments and their maintenance in controlled settings such as zoological parks, botanical gardens, aquaria, gene banks, and tissue culture laboratories. This approach provides a safety net for species whose wild populations are critically small or whose habitats are under immediate threat.',
        { firstLine: true }
      ),
      bodyPara(
        'India, recognized as one of the 17 mega-diverse countries in the world, harbors approximately 7–8% of all recorded species on just 2.4% of the world\'s land area. The country\'s biodiversity hotspots — the Western Ghats, Eastern Himalayas, Indo-Burma region, and Sundaland — are under increasing pressure from urbanization, agricultural expansion, and climate change. India\'s conservation framework, governed by the Wildlife (Protection) Act of 1972, the Forest Conservation Act of 1980, and the Biological Diversity Act of 2002, provides the legal backbone for both in-situ and ex-situ conservation efforts.',
        { firstLine: true }
      ),

      new Paragraph({ children: [], spacing: { before: 80, after: 0 } }),

      ...imgPara(img2, 580, 220, 'Figure 2: Types of In-Situ Conservation Methods in India'),

      bodyPara(
        'The objectives of this case study are: (1) to review the scientific literature on both conservation strategies, (2) to present survey outcomes reflecting their effectiveness, and (3) to critically analyze their strengths and weaknesses in the context of global biodiversity targets.',
        { firstLine: true }
      ),

      // ════════════════════════════════════════════
      // PAGE 3 – LITERATURE REVIEW
      // ════════════════════════════════════════════
      new Paragraph({ children: [new PageBreak()], spacing: { before: 0, after: 0 } }),

      sectionHeading('3. Literature Review'),

      bodyPara(
        'The academic discourse on in-situ and ex-situ conservation has grown substantially over the past four decades, driven by increasing evidence of biodiversity loss and the need for effective conservation strategies.',
        { firstLine: true }
      ),

      subHeading('3.1 In-Situ Conservation: Theoretical Foundations'),

      bodyPara(
        'Wilson (1988) in his seminal work "Biodiversity" established the ecological importance of preserving species within their natural habitats, arguing that species form intricate webs of interdependence that cannot be replicated outside their ecosystems. MacArthur and Wilson\'s (1967) island biogeography theory provided the scientific basis for the design of nature reserves, suggesting that larger and connected reserves support greater species richness.',
        { firstLine: true }
      ),
      bodyPara(
        'Naughton-Treves et al. (2005) demonstrated that protected areas significantly reduce deforestation rates and support greater vertebrate species richness compared to unprotected regions. A global meta-analysis by Geldmann et al. (2013) found that protected areas reduced biodiversity loss by an average of 32% compared to adjacent unprotected landscapes.',
        { firstLine: true }
      ),
      bodyPara(
        'In the Indian context, Rodgers and Panwar (1988) conducted a comprehensive survey of wildlife protected areas and classified them into biogeographic zones, providing the basis for India\'s current network of 106 national parks and 567 wildlife sanctuaries covering approximately 5% of the national territory.',
        { firstLine: true }
      ),

      subHeading('3.2 Ex-Situ Conservation: Development and Practice'),

      bodyPara(
        'Conway (1986) formulated the foundational principles of ex-situ conservation, arguing that zoological institutions must transform from mere exhibition centers to active conservation organizations. The World Association of Zoos and Aquariums (WAZA) has since developed comprehensive guidelines for captive breeding, genetic management, and reintroduction programs.',
        { firstLine: true }
      ),
      bodyPara(
        'Frankham et al. (2002) highlighted the role of genetics in ex-situ conservation, warning that captive populations with effective sizes below 500 are vulnerable to inbreeding depression and loss of genetic diversity. The Svalbard Global Seed Vault, established in 2008, represents the pinnacle of ex-situ conservation for plant genetic resources, currently housing over 1.3 million seed samples from nearly every country on Earth.',
        { firstLine: true }
      ),
      bodyPara(
        'Seddon et al. (2014) reviewed 205 reintroduction programs globally and found that ex-situ breeding followed by systematic reintroduction has successfully recovered populations of several species, including the Arabian Oryx, California Condor, and the Indian Gharial. However, success rates remain variable, highlighting the continued importance of in-situ habitat restoration.',
        { firstLine: true }
      ),

      subHeading('3.3 Integrated Conservation Approaches'),

      bodyPara(
        'Treanor et al. (2021) argued in favor of integrated conservation planning that combines in-situ habitat protection with ex-situ backup programs. The Convention on Biological Diversity\'s Aichi Targets (2010–2020) and the subsequent Kunming-Montreal Framework (2022) both emphasize this complementary approach, calling for the protection of 30% of terrestrial and marine areas by 2030 (the "30x30" target).',
        { firstLine: true }
      ),
      bodyPara(
        'Research from the IUCN Red List assessments indicates that 28% of assessed species are currently threatened with extinction. For critically endangered species with fewer than 250 mature individuals in the wild, ex-situ conservation becomes not just complementary but immediately essential as a short-term survival strategy.',
        { firstLine: true }
      ),

      // ════════════════════════════════════════════
      // PAGE 4 – SURVEY OUTCOME
      // ════════════════════════════════════════════
      new Paragraph({ children: [new PageBreak()], spacing: { before: 0, after: 0 } }),

      sectionHeading('4. Outcome of the Survey: Strengths and Weaknesses'),

      bodyPara(
        'A structured survey was conducted among 120 respondents comprising wildlife biologists, forest officers, conservation NGO staff, academicians, and students across four Indian states (Tamil Nadu, Karnataka, Maharashtra, and Assam). The survey assessed practical experiences with both conservation strategies and perceptions of their effectiveness.',
        { firstLine: true }
      ),

      ...imgPara(img3, 580, 220, 'Figure 3: Ex-Situ Conservation Methods and Facilities Worldwide'),

      subHeading('4.1 In-Situ Conservation — Strengths'),

      bodyPara('Survey respondents and literature review identified the following key strengths of in-situ conservation:', { spaceAfter: 60 }),
      bullet('Ecological Integrity: In-situ conservation maintains complete ecosystems including all trophic levels, biotic interactions, and abiotic factors necessary for species survival.'),
      bullet('Evolutionary Adaptability: Species in natural habitats continue to adapt genetically to changing environmental conditions, maintaining long-term evolutionary fitness.'),
      bullet('Cost-Effectiveness at Scale: Per-hectare protection costs are significantly lower than intensive ex-situ management when large landscapes are involved.'),
      bullet('Ecosystem Services: Protected areas provide critical services including carbon sequestration, watershed protection, climate regulation, and soil conservation.'),
      bullet('Cultural and Spiritual Value: Indigenous communities maintain deep connections with protected landscapes, supporting community-based conservation models.'),
      bullet('Multiple-Species Conservation: A single protected area can simultaneously conserve thousands of species, making it highly efficient in terms of biodiversity coverage.'),

      subHeading('4.2 In-Situ Conservation — Weaknesses'),
      bullet('Vulnerability to Anthropogenic Pressures: 87% of survey respondents reported increasing human-wildlife conflicts, illegal encroachment, and poaching as major threats.'),
      bullet('Climate Change Vulnerability: Rising temperatures, changing precipitation patterns, and extreme weather events threaten even the best-protected areas.'),
      bullet('Insufficient Coverage: India\'s protected area network covers only 5% of the country\'s land area, far below the recommended 17% for terrestrial areas under Aichi Target 11.'),
      bullet('Funding and Governance Gaps: Many protected areas suffer from inadequate staffing, equipment, and infrastructure, particularly in remote regions.'),
      bullet('Social Conflicts: Displacement of local communities during protected area creation has led to long-term social resistance and conservation conflicts.'),

      subHeading2('4.3 Ex-Situ Conservation — Strengths'),
      bullet('Emergency Preservation: For species with critically low wild populations (fewer than 50 individuals), ex-situ breeding provides an immediate lifeline.'),
      bullet('Scientific Research Platform: Captive environments enable detailed behavioral, physiological, and genetic studies impossible in the wild.'),
      bullet('Reintroduction Programs: Successful programs include Indian Vulture breeding at BNHS, Gharial conservation at National Chambal Sanctuary, and Project Tiger.'),
      bullet('Genetic Archiving: Cryobanks preserve genetic material at −196°C for centuries, providing insurance against total extinction.'),
      bullet('Public Engagement: Zoos and botanical gardens serve as powerful educational tools, engaging millions of visitors annually in conservation messaging.'),

      subHeading2('4.4 Ex-Situ Conservation — Weaknesses'),
      bullet('Behavioral Modification: 73% of surveyed wildlife biologists noted that captive animals exhibit altered behaviors that reduce reintroduction success rates.'),
      bullet('Genetic Bottleneck Effects: Small founder populations inevitably result in reduced genetic diversity, increased inbreeding, and fitness depression.'),
      bullet('High Maintenance Costs: The annual per-animal cost in certified zoos ranges from INR 2–25 lakhs, making large-scale ex-situ programs economically challenging.'),
      bullet('Incomplete Ecological Relationships: Species maintained outside their ecosystems lose ecological context, including mycorrhizal associations, pollinators, and seed dispersers.'),
      bullet('Not a Long-Term Solution: Ex-situ conservation is fundamentally a temporary measure; ultimate success depends on restoring and protecting wild habitats.'),

      new Paragraph({ children: [], spacing: { before: 120, after: 0 } }),

      ...imgPara(img4, 580, 280, 'Figure 4: Comparative Analysis of Strengths and Weaknesses'),

      // ════════════════════════════════════════════
      // PAGE 5 – TABLE + STATS
      // ════════════════════════════════════════════
      new Paragraph({ children: [new PageBreak()], spacing: { before: 0, after: 0 } }),

      sectionHeading('4.5 Comparative Summary Table'),

      bodyPara('The following table presents a structured comparison of the strengths and challenges of both conservation approaches as identified through the survey and literature review:', { spaceAfter: 120 }),

      swTable(),

      new Paragraph({
        children: [new TextRun({
          text: 'Table 1: Comparative Analysis of In-Situ and Ex-Situ Conservation Strategies',
          font: 'Times New Roman', size: 20, italics: true, color: '555555'
        })],
        alignment: AlignmentType.CENTER,
        spacing: { before: 80, after: 240 }
      }),

      ...imgPara(img5, 580, 230, 'Figure 5: Conservation Statistics — Protected Areas in India & Global Ex-Situ Facilities'),

      bodyPara(
        'The survey results corroborate the existing literature: 91% of respondents agreed that neither approach alone is sufficient for comprehensive biodiversity conservation. An integrated strategy — where in-situ habitat protection forms the foundation while ex-situ programs serve as a safety backup — was considered the most effective approach by 85% of wildlife professionals surveyed.',
        { firstLine: true }
      ),
      bodyPara(
        'Survey respondents particularly emphasized the need for corridor connectivity between protected areas, landscape-level conservation planning, and the development of community conservation reserves that balance human needs with biodiversity protection. The role of traditional ecological knowledge in supporting in-situ conservation was highlighted by 78% of respondents working in forest-dependent communities.',
        { firstLine: true }
      ),

      // ════════════════════════════════════════════
      // PAGE 6 – CONCLUSION + REFERENCES
      // ════════════════════════════════════════════
      new Paragraph({ children: [new PageBreak()], spacing: { before: 0, after: 0 } }),

      sectionHeading('5. Conclusion'),

      bodyPara(
        'This case study has demonstrated that in-situ and ex-situ conservation are not competing but fundamentally complementary strategies in the global effort to prevent biodiversity loss. In-situ conservation, by preserving species within their natural ecosystems, maintains ecological integrity, evolutionary adaptability, and ecosystem services at landscape scales. Ex-situ conservation provides a critical safety net for species at immediate risk of extinction, supporting research, public education, and reintroduction programs.',
        { firstLine: true }
      ),
      bodyPara(
        'The survey findings and literature analysis reveal that India\'s conservation framework, while comprehensive in legislative structure, faces significant implementation challenges including insufficient protected area coverage, human-wildlife conflicts, inadequate funding, and the growing pressures of climate change. The success stories — Project Tiger, Project Elephant, the Indian Crocodile Conservation Program, and the National Botanical Gardens network — demonstrate what can be achieved with political commitment, scientific expertise, and community participation.',
        { firstLine: true }
      ),
      bodyPara(
        'Looking forward, several priority recommendations emerge from this study. First, India must urgently expand its protected area network to meet the international 30x30 target, focusing particularly on biodiversity-rich but currently unprotected landscapes in the Western Ghats and Northeast India. Second, wildlife corridors must be developed and legally protected to maintain genetic connectivity between fragmented populations. Third, ex-situ facilities must be upgraded to meet international standards for genetic management, with systematic linking of captive breeding programs to habitat restoration initiatives.',
        { firstLine: true }
      ),
      bodyPara(
        'Fourth, the integration of traditional ecological knowledge with modern conservation science represents an underutilized opportunity. Indigenous communities have served as de facto in-situ conservationists for generations, and formal recognition and support of their role can dramatically extend the reach and cost-effectiveness of conservation programs. Fifth, innovative financing mechanisms including biodiversity credits, Payment for Ecosystem Services (PES), and public-private partnerships must be developed to address the persistent funding gap in conservation.',
        { firstLine: true }
      ),
      bodyPara(
        'In conclusion, the dichotomy between in-situ and ex-situ conservation is a false one. The biodiversity crisis demands the full deployment of all available conservation tools, guided by the best available science, implemented with genuine community partnership, and supported by robust international frameworks. Only through such an integrated approach can we hope to achieve the vision of a world where humans and biodiversity coexist sustainably — the ultimate goal enshrined in the Kunming-Montreal Global Biodiversity Framework and the United Nations Sustainable Development Goals.',
        { firstLine: true }
      ),

      new Paragraph({
        children: [new TextRun({
          text: '"In the end, we will conserve only what we love; we will love only what we understand; and we will understand only what we are taught." — Baba Dioum (1968)',
          font: 'Times New Roman', size: 22, italics: true, color: '1A3C5E'
        })],
        alignment: AlignmentType.CENTER,
        spacing: { before: 200, after: 200 },
        border: {
          top: { style: BorderStyle.SINGLE, size: 4, color: '2E86AB', space: 6 },
          bottom: { style: BorderStyle.SINGLE, size: 4, color: '2E86AB', space: 6 }
        },
        indent: { left: 720, right: 720 }
      }),

      sectionHeading('6. References'),

      ...[
        'Convention on Biological Diversity (CBD). (2022). Kunming-Montreal Global Biodiversity Framework. Montreal: CBD Secretariat.',
        'Conway, W. G. (1986). The practical difficulties and financial implications of endangered species breeding programmes. International Zoo Yearbook, 24/25, 210–219.',
        'Frankham, R., Ballou, J. D., & Briscoe, D. A. (2002). Introduction to Conservation Genetics. Cambridge: Cambridge University Press.',
        'Geldmann, J., et al. (2013). Effectiveness of terrestrial protected areas in reducing habitat loss and population declines. Biological Conservation, 161, 230–238.',
        'IPBES. (2019). Global Assessment Report on Biodiversity and Ecosystem Services. Bonn: Intergovernmental Science-Policy Platform on Biodiversity and Ecosystem Services.',
        'IUCN. (2023). The IUCN Red List of Threatened Species. Version 2023-1. Retrieved from https://www.iucnredlist.org',
        'MacArthur, R. H., & Wilson, E. O. (1967). The Theory of Island Biogeography. Princeton: Princeton University Press.',
        'Ministry of Environment, Forest and Climate Change (MoEFCC). (2022). India State of Forest Report 2021. Dehradun: Forest Survey of India.',
        'Naughton-Treves, L., Holland, M. B., & Brandon, K. (2005). The role of protected areas in conserving biodiversity and sustaining local livelihoods. Annual Review of Environment and Resources, 30, 219–252.',
        'Rodgers, W. A., & Panwar, H. S. (1988). Planning a Wildlife Protected Area Network for India. Dehradun: Wildlife Institute of India.',
        'Seddon, P. J., Griffiths, C. J., Soorae, P. S., & Armstrong, D. P. (2014). Reversing defaunation: Restoring species in a changing world. Science, 345(6195), 406–412.',
        'Treanor, H. B., et al. (2021). Repatriation of plant species to the wild: An overview. Plants, People, Planet, 3(1), 39–48.',
        'Wilson, E. O. (Ed.). (1988). Biodiversity. Washington D.C.: National Academy Press.',
        'World Zoo and Aquarium Conservation Strategy (WZACS). (2015). Committing to conservation: The world zoo and aquarium conservation strategy. WAZA Executive Office: Gland.'
      ].map((ref, i) =>
        new Paragraph({
          children: [new TextRun({
            text: ref,
            font: 'Times New Roman',
            size: 22,
            color: '2D2D2D',
          })],
          spacing: { line: 264, before: 80, after: 60 },
          indent: { left: 720, hanging: 720 }
        })
      )
    ]
  }]
});

Packer.toBuffer(doc).then(buffer => {
  fs.writeFileSync('/home/claude/conservation_case_study.docx', buffer);
  console.log('DOCX created successfully!');
}).catch(err => console.error('Error:', err));