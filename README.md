# Blog

This blog is generated from markdown files using the Saait SSG.

## Convert AstroJS frontmatter

Saait uses `.cfg` files to generate the pages.  
You can use `create-cfg.py` to convert AstroJS markdown frontmatter to Saait `.cfg` files.  
Use the flag `--remove-frontmatter` to remove the frontmatter from the markdown files.

## Convert markdown to HTML

Use `convert-pages.sh` to convert markdown files in the `pages` folder to html.  
This requires [smu](https://github.com/Gottox/smu)

Use the following command to generate the site:  
`find pages -type f -name '*.cfg' -print0 | sort -zr | xargs -0 saait`

