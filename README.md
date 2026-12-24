<p align="center"><img src="./profile/contact.gif" width="100%" alt="Mohit Singh · VM-AX · Full-stack developer. Two halftone hands reach for a floating violet emblem."></p>

<h2 align="center">About me</h2>

I’m **Mohit Singh**, a full-stack developer. I build web apps with **React, Node.js, Express and MongoDB**, and I practice algorithms in **Java**.

I like following a feature from the first click to the database. In [FlavorShare](https://github.com/VM-AX/-FlavorShare), that started with a question. If a cook changes a rating from five stars to three, how do I make sure their vote only counts once?

<p align="center"><a href="#projects">Explore my projects</a> &nbsp; · &nbsp; <a href="#java-challenge">Try the Java challenge</a> &nbsp; · &nbsp; <a href="#contacts">Get in touch</a></p>

<h2 align="center">Skills</h2>

<p align="center"><img src="./profile/skills.svg" width="454" alt="JavaScript, Java, C++, HTML, CSS, React, Tailwind CSS, Vite, Node.js, Express, MongoDB, Mongoose, Git, GitHub, npm and JSON"></p>

<h2 align="center">Languages and activity</h2>

<p align="center"><a href="https://github.com/VM-AX?tab=repositories"><img width="100%" src="./profile/activity.svg" alt="Daily GitHub analytics for VM-AX. Language radar, code percentages, repositories, commits in the last year, pull requests and stars."></a></p>

<details>
<summary>How these numbers update</summary>

[GitHub Actions](https://github.com/VM-AX/VM-AX/actions/workflows/profile.yml) checks my public, non-fork repositories daily. Language shares come from the bytes GitHub attributes to each language, excluding this profile. The radar uses a logarithmic scale so smaller languages stay visible.

Commits cover the last 365 days on default branches. Pull requests count those I’ve opened in public repositories. Stars are the ones my public, non-fork repositories have received.

</details>

<h2 align="center">Projects</h2>

### [Resume Roaster](https://github.com/VM-AX/ai-resume-roaster) &nbsp; · &nbsp; Comparing résumé drafts

A score tells you how a draft performed. I wanted to see **which words changed**. The comparison view highlights additions and deletions between versions, down to a single word.

[View the React component](https://github.com/VM-AX/ai-resume-roaster/blob/main/ai-resume-checker-ui-boilerplate-code/src/components/resume/DiffView.jsx) &nbsp; · &nbsp; [Read the comparison logic](https://github.com/VM-AX/ai-resume-roaster/blob/main/backend/src/services/diffService.js)

### [ReThread](https://github.com/VM-AX/Rethread) &nbsp; · &nbsp; A second life for clothes

A jacket with a broken zipper might need a repair before it finds a buyer. I built a way to attach photos to a repair request, describe the damage, and let a repair partner pick up the job.

[Explore repair requests](https://github.com/VM-AX/Rethread/blob/main/backend/controllers/repairController.js) &nbsp; · &nbsp; [See the data model](https://github.com/VM-AX/Rethread/blob/main/backend/models/Repair.js)

### [FlavorShare](https://github.com/VM-AX/-FlavorShare) &nbsp; · &nbsp; One cook, one vote

When a cook changes a rating from five stars to three, the server looks up the existing vote by **user and recipe**, updates the rating, and recalculates the average. The cook gets to change their mind without getting a second vote.

[Read the rating logic](https://github.com/VM-AX/-FlavorShare/blob/main/server/controllers/ratingController.js) &nbsp; · &nbsp; [Explore the recipe page](https://github.com/VM-AX/-FlavorShare/blob/main/client/src/pages/RecipeDetails.jsx)

<h2 align="center">Java challenge</h2>

**Can you turn a square grid 90° clockwise without creating another grid?** Follow the 7 in the bottom-left corner. Where will it land?

<p><a href="https://github.com/VM-AX/Daily-Leetcode/blob/main/0048-rotate-image/0048-rotate-image.java"><img width="100%" src="./rotate.gif" alt="The Java solution transposes the matrix, then reverses every row. The 7 finishes at the top left."></a></p>

<details>
<summary><strong>Reveal the trick and try a harder version</strong></summary>

The 7 moves to the top right when I swap rows and columns. Reversing the top row brings it to the **top left**.

For any cell in an n × n matrix, those two moves look like this.

```text
(row, col)  →  (col, row)  →  (col, n − 1 − row)
```

Only the values above the diagonal need to swap with their counterparts below it. Visiting both halves would undo each swap. That gives **O(n²) time** and **O(1) extra space**.

**What if the grid needs to rotate counterclockwise?** Keep the transpose, then reverse the order of the rows instead of reversing the values inside each row.

[My Java solution](https://github.com/VM-AX/Daily-Leetcode/blob/main/0048-rotate-image/0048-rotate-image.java) · [Try a spiral traversal](https://github.com/VM-AX/Daily-Leetcode/blob/main/0054-spiral-matrix/0054-spiral-matrix.java)

</details>

<h2 align="center">Contacts</h2>

<p align="center">
  <a href="https://www.linkedin.com/in/-mohitsingh/"><img src="./profile/linkedin.svg" height="34" alt="LinkedIn"></a>
  &nbsp;<a href="https://www.instagram.com/_vmax__/"><img src="./profile/instagram.svg" height="34" alt="Instagram"></a>
  &nbsp;<a href="https://github.com/VM-AX?tab=repositories"><img src="./profile/github.svg" height="34" alt="GitHub"></a>
</p>

<!-- Technology marks from https://github.com/devicons/devicon. Each brand belongs to its respective owner. -->
