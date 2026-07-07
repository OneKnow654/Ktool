# 🚀 StackForge

> A modern, extensible React project scaffolding and package installer built with Python.

StackForge detects your existing JavaScript/TypeScript project, understands its framework, and installs/configures libraries such as Tailwind CSS, shadcn/ui, React Hook Form, MUI, GSAP, Framer Motion, Zod, and more.

The project is designed around a **plugin-based installer architecture**, making it easy to add support for new libraries without modifying the core.

---

# Features

- 🔍 Automatic project detection
- 📦 Package manager detection (npm, pnpm, yarn, bun)
- 🎯 Plugin-based installer system
- 🔗 Dependency resolution between installers
- 📁 Automatic folder scaffolding
- 🛠 File patching system
- 📄 Template engine
- ✅ Installation verification
- 🎨 Tailwind CSS v3 & v4 support
- ⚡ Vite integration
- 🧩 Easily extendable architecture

---

# Current Project Structure

```
stackforge/
│
├── main.py
│
├── core/
│   ├── cli.py
│   ├── dependency.py
│   ├── filesystem.py
│   ├── installer.py
│   ├── installer_manager.py
│   ├── menu.py
│   ├── package_manager.py
│   ├── project.py
│   ├── registry.py
│   ├── template_engine.py
│   ├── validator.py
│   │
│   └── patches/
│       ├── imports.py
│       ├── vite.py
│       └── ...
│
├── installers/
│   ├── tailwind.py
│   ├── shadcn.py
│   ├── react_hook_form.py
│   ├── mui.py
│   ├── framer_motion.py
│   ├── motion.py
│   ├── gsap.py
│   ├── anime.py
│   ├── lucide.py
│   ├── lottie.py
│   └── zod.py
│
├── templates/
│   ├── tailwind/
│   ├── shadcn/
│   └── ...
│
└── README.md
```

---

# Architecture Overview

```
          CLI
           │
           ▼
  Project Detector
           │
           ▼
 Project Validator
           │
           ▼
 Installer Registry
           │
           ▼
 Installer Manager
           │
           ▼
 Installer Menu
           │
           ▼
 Dependency Resolver
           │
           ▼
 Ordered Installers
           │
           ▼
 Package Manager
           │
           ▼
 Configure Files
           │
           ▼
 Verify Installation
```

---

# Core Components

## ProjectDetector

Responsible for detecting the current project.

Detects:

- Framework
- Language
- Package manager
- Existing libraries
- Tailwind version
- TypeScript
- Node modules

Returns a `ProjectInfo` object used throughout the application.

---

## ProjectInfo

Represents the detected project.

Contains information such as:

```python
framework
language
package_manager
dependencies
dev_dependencies
tailwind
tailwind_version
```

Helper methods:

```python
has_package("react-hook-form")
has_package("@mui/material")
```

---

## PackageManager

Executes all package manager commands.

Example:

```python
pm.install(...)
pm.install_dev(...)
pm.exec(...)
```

Automatically supports:

- npm
- pnpm
- yarn
- bun

---

## Installer Registry

Automatically discovers every installer inside:

```
installers/
```

No manual registration is required.

Adding a new file automatically registers a new installer.

---

## Installer Manager

Creates installer instances.

Responsibilities:

- Instantiate installers
- Filter supported installers
- Resolve dependencies
- Execute installers

---

## Dependency Resolver

Orders installers before execution.

Example:

```
User selects:

shadcn/ui

↓

Resolver

Tailwind CSS

↓

shadcn/ui
```

Ensures required installers always execute first.

---

## FileSystem

Utility class for:

- Creating folders
- Copying files
- Reading files
- Writing files
- Updating files

---

## Template Engine

Copies predefined templates into the user's project.

Example:

```
templates/

tailwind/
    tailwind.config.js

↓

Project/

tailwind.config.js
```

---

## Patch System

Instead of replacing files, StackForge patches existing files safely.

Examples:

- Add imports
- Update Vite config
- Inject plugins
- Modify CSS
- Preserve user code

---

# Installer Lifecycle

Every installer follows the same lifecycle.

```
install()

↓

configure()

↓

scaffold()

↓

verify()
```

---

# Installer Metadata

Each installer contains metadata.

Example:

```python
id = "tailwind"

name = "Tailwind CSS"

category = "Styling"

priority = 10

requires = []

runtime_dependencies = [
    "tailwindcss"
]

dev_dependencies = [
    "@tailwindcss/vite"
]
```

This allows StackForge to:

- display menus
- resolve dependencies
- install packages
- detect conflicts

without hardcoding behavior.

---

# Adding a New Installer

Create a file inside:

```
installers/
```

Example:

```python
from core.installer import BaseInstaller


class ExampleInstaller(BaseInstaller):

    id = "example"

    name = "Example"

    category = "Utility"

    runtime_dependencies = [
        "example-package"
    ]

    def supported(self):
        return True

    def already_installed(self):
        return self.project.has_package(
            "example-package"
        )
```

No additional registration is required.

---

# Current Supported Installers

### Styling

- Tailwind CSS

---

### UI Components

- shadcn/ui
- MUI

---

### Forms

- React Hook Form

---

### Validation

- Zod

---

### Icons

- Lucide React

---

### Animation

- Framer Motion
- Motion
- GSAP
- Anime.js
- Lottie React

---

# Installation Flow

```
Select Packages

↓

Dependency Resolver

↓

Install npm packages

↓

Configure project

↓

Create folders

↓

Generate templates

↓

Patch files

↓

Verify installation
```

---

# Future Roadmap

## UI Libraries

- Mantine
- Chakra UI
- Ant Design

## Forms

- Formik

## State Management

- Zustand
- Redux Toolkit
- Jotai
- Recoil

## Data Fetching

- TanStack Query
- SWR

## Routing

- React Router

## Utilities

- clsx
- tailwind-merge
- class-variance-authority

## Tooling

- ESLint
- Prettier
- Husky
- lint-staged

## Authentication

- Clerk
- Auth.js
- Firebase Auth

## Backend

- Supabase
- Appwrite
- PocketBase

## Database

- Prisma
- Drizzle ORM

---

# Design Goals

StackForge is designed around four core principles:

- **Extensible** — New installers can be added without changing the core.
- **Safe** — Existing project files are patched rather than overwritten.
- **Modular** — Each installer is isolated and self-contained.
- **Framework-aware** — Detects project type and configures libraries appropriately.

---

# License

MIT License
