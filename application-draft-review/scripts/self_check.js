/* MIT-0. Mechanical core adapted from Obviously Not web commit
 * 01336c92518a572cd576c2a55393656cbdd96f67. See docs/mechanical-checks.md.
 * Offline counts and heuristic text matches, not a compliance certificate. */
(function (root) {
  "use strict";

  var ORDER = ["cross-reference", "federal-research", "joint-research", "incorporation", "prior-disclosure",
    "background", "summary", "drawings-description", "detailed-description"];

  /* 37 CFR 1.77(b), section by section, with the words a heading for it uses. Each
     pattern must match the whole heading (after bareHeading removes a leading
     enumerator and a trailing colon), so a subheading such as "Description of Figure
     2" or "Background Subtraction Module" does not switch the section. The first
     rule that matches wins. Adapted from step2-structure.py SECTION_RULES. */
  var SECTION_RULES = [
    ["cross-reference", new RegExp("^(cross[- ]?references?( to related applications?)?|related applications?|priority claims?|claims? (of|to) priority|benefit claims?)$")],
    ["federal-research", new RegExp("^(statement\\b.{0,60}\\b)?(federally[- ]sponsored\\b.*|government (license )?(rights|interest|support)\\b.*)$")],
    ["joint-research", new RegExp("^((statement\\b.{0,40}\\b)?(the )?names of the parties to a )?joint research agreements?$")],
    ["incorporation", new RegExp("^((reference to |incorporation by reference of )(an? )?)?(sequence listing|tables?|computer program listing( appendix)?)\\b.*$|^incorporation by reference$")],
    ["prior-disclosure", new RegExp("^(statement regarding )?prior disclosures?\\b.*$|^grace period( disclosures?)?$")],
    ["detailed-description", new RegExp("^(detailed descriptions?( of (the )?(invention|disclosure|drawings|(preferred |example |exemplary |illustrative )?(embodiments?|implementations?)))?|descriptions? of (the )?(preferred |example |exemplary |illustrative )?(embodiments?|implementations?)|description)$")],
    ["drawings-description", new RegExp("^(brief )?descriptions? of (the )?(several views of the )?(drawings?|figures?)$")],
    ["summary", new RegExp("^((brief )?summary( of (the )?(invention|disclosure))?|(brief description|overview) of (the )?invention)$")],
    ["background", new RegExp("^(background( of (the )?(invention|disclosure|technology|art))?|(technical )?field( of (the )?(invention|disclosure|technology))?|(description of )?(the )?related art|prior art)$")],
    /* The claims and the abstract end the description, so only a whole heading counts:
       "Abstraction layer" or "Claims processing" is not one. */
    ["claims", new RegExp("^(what is claimed( is)?|claims?|we claim|i claim)$")],
    ["abstract", new RegExp("^abstract( of the (disclosure|invention))?$")]
  ];

  /* "I. BACKGROUND", "2. SUMMARY:" and "WHAT IS CLAIMED IS:" are headings too. */
  function bareHeading(t) {
    return String(t).trim().replace(/^([IVXLC]+|\d{1,2}|[A-Z])\.\s+/, "").replace(/\s*:$/, "");
  }

  var STOP = {};
  ("a about above according after again against also among an and any are as at based be been " +
   "being below between both but by can comprise comprises comprising configured cause causing could data " +
   "determine determining each either first for from further having herein however if in including into " +
   "is it its least more most not of on one or other plurality receive receiving respective said second " +
   "set such than that the their them then there thereby therein these third this those through to under " +
   "upon using via wherein whether which while with within without").split(" ").forEach(function (w) { STOP[w] = true; });

  var NOT_NAMES = {};
  ("fig figs figure figures claim claims paragraph paragraphs section sections chapter page pages table tables " +
   "equation about approximately than least most and or to of in the year years from over under up by with for " +
   "version rfc iso ieee release usc cfr no number ser pub step steps operation operations block blocks act acts")
    .split(" ").forEach(function (w) { NOT_NAMES[w] = true; });

  /* A figure label is a number with an optional single suffix letter (1, 1A). After a
     FIG/FIGS prefix, labels may follow joined by "and", "or" or a range word; after a
     plural FIGS prefix, also by commas. Only "-", "to" and "through" are ranges. */
  var FIG_LABEL = "\\d+(?:[A-Z](?![A-Z]))?";
  /* "FIG. 1 through FIG. 3" and "FIG. 1A to FIG. 1C" are one range: a later label may repeat the prefix. */
  var FIG_SEP = "\\s*(?:,\\s*(?:and|or)?|and|or|-|\\u2013|to|through)\\s*(?:FIG(?:URE)?S?\\.?\\s*)?";
  var FIG_RE = "\\bFIG(?:URE)?(S)?\\.?\\s*(" + FIG_LABEL + "(?:" + FIG_SEP + FIG_LABEL + ")*)";
  var NUMERAL_RE = "\\b([A-Za-z][A-Za-z-]{2,})\\s+(\\d{2,4}[a-z]?)\\b";
  var CLAIM_REF_RE = "\\bclaims?\\s+(\\d+)";
  var INCORP_RE = new RegExp("incorporat\\w*\\b.{0,80}\\breference", "i");

  var MINOR = {};
  "a an and as at by for in of on or the to with".split(" ").forEach(function (w) { MINOR[w] = true; });

  var LETTER = new RegExp("\\p{L}", "u");
  function isAlpha(ch) { return !!ch && LETTER.test(ch); }
  function isUpper(ch) { return isAlpha(ch) && ch !== ch.toLowerCase() && ch === ch.toUpperCase(); }
  function chars(s) { return Array.from(s); }
  function words(s) { var t = String(s).trim(); return t ? t.split(/\s+/) : []; }

  function sectionOf(heading) {
    var h = bareHeading(heading).toLowerCase();
    for (var i = 0; i < SECTION_RULES.length; i++) {
      if (SECTION_RULES[i][1].test(h)) { return SECTION_RULES[i][0]; }
    }
    return null;
  }

  function skeleton(headings) {
    var out = [];
    headings.forEach(function (h) {
      var s = sectionOf(h);
      if (s && (out.length === 0 || out[out.length - 1] !== s)) { out.push(s); }
    });
    return out;
  }

  /* A crude suffix stripper, so that installed and install meet. Not a lemmatizer. */
  var SUFFIXES = ["ations", "ation", "ings", "ing", "ers", "er", "ed", "es", "ly", "s"];
  function stem(word) {
    for (var i = 0; i < SUFFIXES.length; i++) {
      var suf = SUFFIXES[i];
      if (word.length - suf.length >= 4 && word.slice(word.length - suf.length) === suf) {
        word = word.slice(0, word.length - suf.length);
        break;
      }
    }
    return (word.charAt(word.length - 1) === "e" && word.length > 4) ? word.slice(0, word.length - 1) : word;
  }

  function figures(text) {
    var out = {};
    var re = new RegExp(FIG_RE, "gi");
    var part = new RegExp("(" + FIG_LABEL + ")|(-|\\u2013|to|through)|(,)|(and|or)", "gi");
    var m;
    while ((m = re.exec(text)) !== null) {
      var p;
      var prev = null;
      var range = false;
      var last = false;
      var list = m[2];
      part.lastIndex = 0;
      while ((p = part.exec(list)) !== null) {
        if (p[2]) { range = true; continue; }
        /* After "1 and 2" the list is over: in "FIGS. 1 and 2, 100 denotes", 100 is a part. */
        /* "In FIG. 1, 200 denotes" is one figure: after a singular FIG a comma joins
           labels only when the next one repeats the prefix. */
        if (p[3]) {
          if (last || (!m[1] && !/^\s*FIG/i.test(list.slice(part.lastIndex)))) { break; }
          continue;
        }
        if (p[4]) { last = true; continue; }
        var label = p[1].toUpperCase();
        var n = parseInt(label, 10);
        var suf = label.replace(/^\d+/, "");
        out[label] = true;
        if (range && prev) {
          if (!prev.suf && !suf && n > prev.n && n - prev.n < 30) {
            for (var i = prev.n + 1; i < n; i++) { out[String(i)] = true; }
          } else if (prev.suf && suf && n === prev.n && suf > prev.suf) {
            for (var c = prev.suf.charCodeAt(0) + 1; c < suf.charCodeAt(0); c++) { out[n + String.fromCharCode(c)] = true; }
          }
        }
        prev = { n: n, suf: suf };
        range = false;
      }
    }
    return out;
  }

  /* A bare number on one side stands for any lettered figure of that number on the
     other, since the text gave no suffix to compare. */
  function hasFigure(set, f) {
    var n = String(parseInt(f, 10));
    if (set[f] || (f !== n && set[n])) { return true; }
    if (f === n) {
      return Object.keys(set).some(function (k) { return String(parseInt(k, 10)) === n; });
    }
    return false;
  }

  function byNumber(a, b) { return parseInt(a, 10) - parseInt(b, 10) || (a < b ? -1 : a > b ? 1 : 0); }

  /* Short lines with no sentence punctuation, mostly in capitals or title case and
     naming a section, are headings. Ported from step2-structure.py p_headings. */
  function looksLikeHeading(t) {
    t = bareHeading(t);
    var ws = words(t);
    /* Most headings are short, but a few 37 CFR 1.77(b) headings run past nine words
       ("Statement Regarding Prior Disclosures by the Inventor or a Joint Inventor"). */
    if (ws.length < 1 || ws.length > 30 || (ws.length > 9 && sectionOf(t) === null)) { return false; }
    if (/[.;:,]\s*$|[.;]\s/.test(t) || /^[\[\]\d\s]+$/.test(t)) { return false; }
    var letters = chars(t).filter(isAlpha);
    if (letters.length < 4) { return false; }
    var upper = letters.filter(isUpper).length / letters.length;
    /* Title case leaves short joining words in lower case ("Brief Description of the Drawings"). */
    var alphaFirst = ws.filter(function (w) { return isAlpha(chars(w)[0]) && !MINOR[w.toLowerCase()]; });
    var titled = alphaFirst.filter(function (w) { return isUpper(chars(w)[0]); }).length / Math.max(1, alphaFirst.length);
    return upper > 0.8 || (titled >= 0.75 && sectionOf(t) !== null);
  }

  function parseDescription(text) {
    var headings = [];
    var paragraphs = [];
    var sec = "before-first-heading";
    var pending = null;
    var count = 0;
    var stoppedAt = null;
    var lines = String(text || "").split(/\r\n|\r|\n/);
    for (var i = 0; i < lines.length; i++) {
      var line = lines[i].trim();
      if (!line) { continue; }
      var num = /^\[(\d{1,5})\]\s*(.*)$/.exec(line);
      if (!num) {
        var heading = null;
        var md = /^#{1,6}\s+(.*)$/.exec(line);
        if (md) { heading = md[1].trim(); } else if (looksLikeHeading(line)) { heading = line; }
        if (heading !== null) {
          var s = sectionOf(heading);
          if (s === "claims" || s === "abstract") { stoppedAt = heading; break; }
          headings.push({ text: heading, section: s });
          sec = s || sec;
          continue;
        }
      }
      var loc;
      var body;
      if (num) {
        if (!num[2]) { pending = "[" + num[1] + "]"; continue; }
        loc = "[" + num[1] + "]";
        body = num[2];
      } else {
        loc = pending;
        body = line;
      }
      pending = null;
      count += 1;
      paragraphs.push({ loc: loc || ("paragraph " + count), section: sec, text: body });
    }
    return { headings: headings, paragraphs: paragraphs, stoppedAt: stoppedAt };
  }

  function parseClaims(text) {
    var clm = String(text || "").replace(/[\r\n]+/g, " ");
    /* A claim starts with its number (or a range, "2-5.") and then a capital letter, a
       quotation mark or an amendment status in parentheses. */
    var START = "\\d{1,3}(?:\\s*[-\\u2013]\\s*\\d{1,3})?\\s*\\.\\s+(?:\\(|[A-Z\"\\u201c'\\u2018])";
    var re = new RegExp("(?:^|\\s)(\\d{1,3})(?:\\s*[-\\u2013]\\s*(\\d{1,3}))?\\s*\\.\\s+(.*?)(?=\\s" + START + "|$)", "g");
    var out = [];
    var m;
    while ((m = re.exec(clm)) !== null) {
      /* An amendment status such as "(Currently amended)" is not claim text, and a
         claim left with no text, such as "2. (Canceled)", no longer exists. */
      var text = m[3].trim().replace(/^\([^)]{1,40}\)\s*/, "");
      if (!text) { continue; }
      var first = parseInt(m[1], 10);
      var lastNum = m[2] ? parseInt(m[2], 10) : first;
      for (var k = first; k <= lastNum && k - first < 100; k++) { out.push({ num: k, text: text }); }
    }
    return out;
  }

  function claimRefs(text) {
    var re = new RegExp(CLAIM_REF_RE, "gi");
    var out = [];
    var m;
    while ((m = re.exec(text)) !== null) { out.push(m[1]); }
    return out;
  }

  function check(input) {
    input = input || {};
    var kind = input.kind === "P" ? "P" : "N";
    var d = parseDescription(input.description);
    var claims = parseClaims(input.claims);
    var title = String(input.title || "").trim();
    var abstract = String(input.abstract || "").trim();
    var out = { type: kind, findings: [], read: {}, notRun: [] };

    function find(cid, rule, what, where, data) {
      var f = { check: cid, rule: rule, finding: what };
      if (where) { f.where = where; }
      if (data) { f.data = data; }
      out.findings.push(f);
    }

    var paras = d.paragraphs;
    var desc = paras.map(function (p) { return p.text; }).join(" ");
    var heads = d.headings.map(function (h) { return h.text; });
    var sk = skeleton(heads);

    if (kind === "N") {
      var idx = sk.filter(function (s) { return ORDER.indexOf(s) >= 0; }).map(function (s) { return ORDER.indexOf(s); });
      var sorted = idx.slice().sort(function (a, b) { return a - b; });
      if (idx.join(",") !== sorted.join(",")) {
        find("M1", "R29", "sections out of the 1.77(b) order: " + sk.join(" > "), null, { skeleton: sk });
      }
      /* A draft with no drawings needs no section describing them. */
      var hasDrawings = Object.keys(figures(desc)).length > 0;
      ["drawings-description", "detailed-description"].forEach(function (s) {
        if (s === "drawings-description" && !hasDrawings) { return; }
        if (sk.indexOf(s) < 0) { find("M1", "R29", "no " + s.replace(/-/g, " ") + " section", null, { section: s }); }
      });
      var titleLen = chars(title).length;
      if (titleLen > 500) { find("M2", "R30", "title has " + titleLen + " characters", null, { count: titleLen }); }
      var abstractWords = words(abstract).length;
      if (abstractWords > 150) { find("M3", "R31", "abstract has " + abstractWords + " words", null, { count: abstractWords }); }
    } else {
      out.notRun.push("M1", "M2", "M3");
    }

    var listed = figures(paras.filter(function (p) { return p.section === "drawings-description"; }).map(function (p) { return p.text; }).join(" "));
    var used = figures(paras.filter(function (p) { return p.section !== "drawings-description"; }).map(function (p) { return p.text; }).join(" "));
    var listedKeys = Object.keys(listed).sort(byNumber);
    var usedKeys = Object.keys(used).sort(byNumber);
    if (sk.indexOf("drawings-description") < 0) { out.notRun.push("M4"); }
    listedKeys.forEach(function (f) {
      if (!hasFigure(used, f)) { find("M4", "R28", "FIG. " + f + " is listed but never referred to in the description", null, { figure: f, way: "listed" }); }
    });
    if (listedKeys.length) {
      usedKeys.forEach(function (f) {
        if (!hasFigure(listed, f)) { find("M4", "R28", "FIG. " + f + " is referred to but not listed", null, { figure: f, way: "used" }); }
      });
    }

    var nums = {};
    claims.forEach(function (c) { nums[c.num] = true; });
    claims.forEach(function (c) {
      var t = /^\d+\./.test(c.text) ? c.text.slice(c.text.indexOf(".") + 1) : c.text;
      claimRefs(t).forEach(function (ref) {
        if (parseInt(ref, 10) >= c.num || !nums[parseInt(ref, 10)]) {
          find("M5", "R35", "claim " + c.num + " refers to claim " + ref + ", which is not an existing earlier claim", null, { claim: c.num, ref: ref });
        }
      });
    });

    var independent = 0;
    if (claims.length) {
      var descStems = {};
      (desc.toLowerCase().match(/[a-z]{4,}/g) || []).forEach(function (w) { descStems[stem(w)] = true; });
      claims.forEach(function (c) {
        if (claimRefs(c.text).length) { return; }
        independent += 1;
        var seen = {};
        (c.text.toLowerCase().match(/[a-z]{4,}/g) || []).forEach(function (w) { if (!STOP[w]) { seen[w] = true; } });
        Object.keys(seen).sort().forEach(function (w) {
          if (!descStems[stem(w)]) { find("M6", "R23", "claim " + c.num + " word not found in the description: " + w, null, { claim: c.num, word: w }); }
        });
      });
    } else {
      out.notRun.push("M5", "M6");
    }

    var names = {};
    paras.forEach(function (p) {
      var re = new RegExp(NUMERAL_RE, "g");
      var m;
      while ((m = re.exec(p.text)) !== null) {
        var word = m[1];
        var num = m[2];
        if (NOT_NAMES[word.toLowerCase()] || /^(19|20)\d\d$/.test(num)) { continue; }
        if (!names[num]) { names[num] = { order: [], counts: {}, shown: {} }; }
        var key = stem(word.toLowerCase());
        if (!(key in names[num].counts)) { names[num].order.push(key); names[num].counts[key] = 0; names[num].shown[key] = word.toLowerCase(); }
        names[num].counts[key] += 1;
      }
    });
    Object.keys(names).sort().forEach(function (num) {
      var c = names[num];
      var ranked = c.order.slice().sort(function (a, b) { return c.counts[b] - c.counts[a]; });
      var top = ranked.filter(function (w) { return c.counts[w] >= 2; });
      if (top.length >= 2) {
        find("M7", "R26", "numeral " + num + " follows more than one name: " + top.slice(0, 4).join(", "), null,
          { numeral: num, names: top.slice(0, 4).map(function (k) { return c.shown[k]; }) });
      }
    });

    paras.forEach(function (p) {
      if (INCORP_RE.test(p.text)) { find("M8", "R36", "incorporation by reference, for question B12", p.loc, null); }
    });

    out.read = {
      headings: d.headings,
      paragraphs: paras.length,
      claims: claims.length,
      independent: independent,
      titleCharacters: chars(title).length,
      abstractWords: words(abstract).length,
      figureReferences: usedKeys.length,
      stoppedAt: d.stoppedAt
    };
    return out;
  }

  var api = { check: check, parseDescription: parseDescription, parseClaims: parseClaims, figures: figures,
    stem: stem, sectionOf: sectionOf, skeleton: skeleton, looksLikeHeading: looksLikeHeading };
  root.PatentSelfCheck = api;

})(typeof globalThis !== "undefined" ? globalThis : this);
