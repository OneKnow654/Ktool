#!/usr/bin/env node

import fs from "fs";
import path from "path";
import { execSync } from "child_process";

/* =====================================================
   SAFE EXEC WRAPPER
===================================================== */
function safeExec(cmd) {
  try {
    execSync(cmd, { stdio: "inherit" });
  } catch (err) {
    console.error(`❌ Command failed: ${cmd}`);
    process.exit(1);
  }
}

/* =====================================================
   AUTO LOAD INQUIRER (ROBUST ESM FIX)
===================================================== */
async function loadInquirer() {
  try {
    const mod = await import("inquirer");
    return mod.default || mod;
  } catch (err) {
    console.log("\n⚠️ inquirer not found. Installing...\n");
    safeExec("npm install inquirer");
    const mod = await import("inquirer");
    return mod.default || mod;
  }
}

/* =====================================================
   PROJECT TYPE DETECTION (IMPROVED)
===================================================== */
function detectProjectType() {
  return fs.existsSync("tsconfig.json") ? "ts" : "js";
}

/* =====================================================
   CATEGORY CONFIG
===================================================== */
const categories = {
  "UI Components": {
    "shadcn/ui": [],
    MUI: ["@mui/material", "@emotion/react", "@emotion/styled"],
    Mantine: ["@mantine/core", "@mantine/hooks"],
  },

  Styling: {
    "Tailwind CSS": ["tailwindcss", "postcss", "autoprefixer"],
    Sass: ["sass"],
  },

  Forms: {
    "React Hook Form": ["react-hook-form"],
    Zod: ["zod"],
    Formik: ["formik"],
  },

  "State Management": {
    Zustand: ["zustand"],
    "Redux Toolkit": ["@reduxjs/toolkit", "react-redux"],
  },

  "Data Fetching": {
    "TanStack Query": ["@tanstack/react-query"],
    SWR: ["swr"],
  },

  Animation: {
    Motion: ["motion"],
    "Frame Motion": ["framer-motion"],
    GSAP: ["gsap"],
  },

  Optimization: {
    Sharp: ["sharp"],
    "Vite Imagetools": ["vite-imagetools"],
    "Vite ImageMin": ["vite-plugin-imagemin"],
  },
};

/* =====================================================
   FOLDER STRUCTURE
===================================================== */
function ensureFolderStructure() {
  const base = [
    "src/components",
    "src/components/ui",
    "src/components/shared",
    "src/components/sections",
    "src/components/block",
    "src/assets/image",
    "src/assets/video",
    "src/assets/lottie",
    "src/assets/fonts",
    "src/pages",
    "src/forms",
    "src/schemas",
    "src/hooks",
    "src/utils",
    "src/data",
    "src/styles",
  ];

  const tsExtra = ["src/types", "src/interfaces"];
  const folders = detectProjectType() === "ts" ? [...base, ...tsExtra] : base;

  console.log("\n📁 Checking folder structure...\n");

  const root = process.cwd();

  folders.forEach((folder) => {
    const fullPath = path.join(root, folder);

    if (!fs.existsSync(fullPath)) {
      fs.mkdirSync(fullPath, { recursive: true });
      console.log(`✔ Created: ${folder}`);
    } else {
      console.log(`✔ Exists: ${folder}`);
    }
  });
}

/* =====================================================
   TAILWIND SETUP (FIXED)
===================================================== */
function setupSmartTailwind() {
  console.log("\n🎨 Setting up Tailwind...\n");

  safeExec("npm install -D tailwindcss postcss autoprefixer");

  /* ---------------- tailwind config ---------------- */
  if (!fs.existsSync("tailwind.config.js")) {
    fs.writeFileSync(
      "tailwind.config.js",
      `export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  darkMode: "class",
  theme: {
    extend: {
      colors: {
      /* all the color present in here */
      },
      fontFamily: {
        sans: [], // centerilized font system eg:  sans: ["Inter", "system-ui", "sans-serif"],
      },
      fontSize: {
      "fs-xs": ["clamp(0.75rem, 0.7vw, 0.875rem)", { lineHeight: "1.4", letterSpacing: "0em" }],
      "fs-sm": ["clamp(0.875rem, 0.8vw, 1rem)", { lineHeight: "1.5", letterSpacing: "0em" }],
      "fs-base": ["clamp(1rem, 1vw, 1.125rem)", { lineHeight: "1.6", letterSpacing: "0em" }],
      "fs-lg": ["clamp(1.125rem, 1.5vw, 1.375rem)", { lineHeight: "1.6", letterSpacing: "-0.01em" }],
      "fs-xl": ["clamp(1.25rem, 2vw, 1.75rem)", { lineHeight: "1.5", letterSpacing: "-0.01em" }],
      "fs-2xl": ["clamp(1.5rem, 3vw, 2.25rem)", { lineHeight: "1.4", letterSpacing: "-0.02em" }],
      "fs-3xl": ["clamp(2rem, 4vw, 3rem)", { lineHeight: "1.3", letterSpacing: "-0.03em" }],
      "fs-4xl": ["clamp(2.5rem, 5vw, 4rem)", { lineHeight: "1.2", letterSpacing: "-0.04em" }],
      "fs-5xl": ["clamp(3rem, 6vw, 5rem)", { lineHeight: "1.1", letterSpacing: "-0.05em" }],
      },
    },
  },
  plugins: [],
};
`,
    );
    console.log("✔ tailwind.config.js created");
  }

  /* ---------------- postcss config ---------------- */
  if (!fs.existsSync("postcss.config.js")) {
    fs.writeFileSync(
      "postcss.config.js",
      `export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
};
`,
    );
    console.log("✔ postcss.config.js created");
  }

  /* ---------------- global css ---------------- */
  const cssPath = path.join("src", "styles", "global.css");

  if (!fs.existsSync(cssPath)) {
    fs.writeFileSync(
      cssPath,
      `@tailwind base;
@tailwind components;
@tailwind utilities;

body {
  @apply font-sans;
}
`,
    );
    console.log("✔ global.css created");
  }

  injectTailwindImport();
  console.log("\n✅ Tailwind setup completed!");
}

/* =====================================================
   SAFE TAILWIND INJECTION
===================================================== */
function injectTailwindImport() {
  const candidates = [
    "src/main.tsx",
    "src/main.jsx",
    "src/index.tsx",
    "src/index.jsx",
  ];

  const root = process.cwd();

  for (const file of candidates) {
    const fullPath = path.join(root, file);

    if (!fs.existsSync(fullPath)) continue;

    let content = fs.readFileSync(fullPath, "utf-8");

    if (!content.includes("global.css")) {
      content = `import "./styles/global.css";\n` + content;
      fs.writeFileSync(fullPath, content);
      console.log(`✔ Tailwind injected into ${file}`);
      return;
    }
  }

  console.log("⚠️ No entry file found for Tailwind injection");
}

/* =====================================================
   TYPE SCRIPT SETUP
===================================================== */
function setupTypeScript() {
  console.log("\n📘 Installing TypeScript...\n");

  safeExec("npm install -D typescript @types/react @types/react-dom");

  console.log("✔ TypeScript setup completed");
}

/* =====================================================
   MAIN RUNNER
===================================================== */
async function run() {
  const inquirer = await loadInquirer();

  console.log("\n🚀 React + Vite Stack Generator\n");

  const projectType = detectProjectType();
  console.log(`📦 Detected Project Type: ${projectType.toUpperCase()}`);

  let finalPackages = [];

  const { selectedCategories } = await inquirer.prompt([
    {
      type: "checkbox",
      name: "selectedCategories",
      message: "Select categories:",
      choices: Object.keys(categories),
    },
  ]);

  for (const category of selectedCategories) {
    const libs = categories[category];

    const { selectedLibs } = await inquirer.prompt([
      {
        type: "checkbox",
        name: "selectedLibs",
        message: `Select ${category}:`,
        choices: Object.keys(libs),
      },
    ]);

    selectedLibs.forEach((lib) => {
      finalPackages.push(...libs[lib]);
    });
  }

  finalPackages = [...new Set(finalPackages)];

  if (!finalPackages.length) {
    console.log("❌ No packages selected.");
    return;
  }

  console.log("\n📦 Packages to install:\n");
  console.log(finalPackages.join("\n"));

  const { confirm } = await inquirer.prompt([
    {
      type: "confirm",
      name: "confirm",
      message: "Proceed with installation?",
    },
  ]);

  if (!confirm) {
    console.log("❌ Cancelled");
    return;
  }

  console.log("\n⚡ Installing packages...\n");
  safeExec(`npm install ${finalPackages.join(" ")}`);

  ensureFolderStructure();

  if (finalPackages.includes("tailwindcss")) {
    setupSmartTailwind();
  }

  if (projectType === "ts") {
    setupTypeScript();
  }

  console.log("\n🎉 Setup Completed Successfully!");
}

run();
