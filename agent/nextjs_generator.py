# agent/nextjs_generator.py
import os

class NextJSGenerator:

    def create_project(self, out_dir, components=None):
        """
        Creates basic Next.js project structure without relying on components dict.
        The index.js page is already created by ComponentGenerator.
        """
        os.makedirs(out_dir, exist_ok=True)
        os.makedirs(os.path.join(out_dir, "pages"), exist_ok=True)
        os.makedirs(os.path.join(out_dir, "public"), exist_ok=True)

        # package.json → using stable Next.js version
        package_json = {
            "name": "asana-clone",
            "version": "1.0.0",
            "scripts": {
                "dev": "next dev",
                "build": "next build",
                "start": "next start"
            },
            "dependencies": {
                "next": "13.5.6",
                "react": "18.2.0",
                "react-dom": "18.2.0"
            }
        }

        import json
        with open(os.path.join(out_dir, "package.json"), "w") as f:
            f.write(json.dumps(package_json, indent=2))

        # next.config.js
        with open(os.path.join(out_dir, "next.config.js"), "w") as f:
            f.write('module.exports = { reactStrictMode: false };')

        # tailwind.config.js
        with open(os.path.join(out_dir, "tailwind.config.js"), "w") as f:
            f.write("""
module.exports = {
  content: ['./pages/**/*.{js,jsx}', './components/**/*.{js,jsx}'],
  theme: { extend: {} },
  plugins: [],
};
""")
