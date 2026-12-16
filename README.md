<p><img width="100%" src="./event-horizon.gif" alt="Mohit Singh · VM-AX · Full-stack developer. Violet light orbits a black hole."></p>

<p align="center"><a href="https://www.linkedin.com/in/-mohitsingh/"><strong>LinkedIn</strong></a> &nbsp; · &nbsp; <a href="#projects">Projects</a> &nbsp; · &nbsp; <a href="#java-challenge">Java challenge</a> &nbsp; · &nbsp; <a href="https://github.com/VM-AX?tab=repositories">Repositories</a></p>

## Hey, I’m Mohit.

I build web apps in **JavaScript** and solve algorithm problems in **Java**. I like following a feature all the way from the first click in React to the data that ends up in MongoDB.

Take a five-star rating. What happens when the same person comes back tomorrow and changes it to three? That little question shaped how I built [ratings in FlavorShare](https://github.com/VM-AX/-FlavorShare/blob/main/server/controllers/ratingController.js).

<p><img width="100%" src="./stack.png" alt="Languages and tools: JavaScript, Java, C++, HTML, CSS, Git, React, Tailwind CSS, Node.js, Express, MongoDB and Vite."></p>

<p><a href="https://github.com/VM-AX?tab=repositories"><img width="100%" src="./activity.png" alt="Public GitHub snapshot on 16 December 2026. 196 commits, 7 repositories, 21 distinct algorithm problems and 0 stars earned."></a></p>

<details>
<summary>How I counted the numbers</summary>

This snapshot counts commits attributed to **VM-AX** on the default branches of my public repositories, through [ec4d2d5](https://github.com/VM-AX/VM-AX/commit/ec4d2d5da63b38d6feee0158220509bfc51e6f93). The chart covers 2026 through December 16. Stars are those received by the repositories. I counted each problem in [Daily LeetCode](https://github.com/VM-AX/Daily-Leetcode) once, even when I solved it more than once.

</details>

## Projects

### [Resume Roaster](https://github.com/VM-AX/ai-resume-roaster) &nbsp; · &nbsp; Comparing résumé drafts

A score tells you how a draft performed. I wanted to see **which words changed**. The comparison view highlights additions and deletions between versions, down to a single word.

[View the React component](https://github.com/VM-AX/ai-resume-roaster/blob/main/ai-resume-checker-ui-boilerplate-code/src/components/resume/DiffView.jsx) &nbsp; ↗ &nbsp; [Read the comparison logic](https://github.com/VM-AX/ai-resume-roaster/blob/main/backend/src/services/diffService.js)

### [ReThread](https://github.com/VM-AX/Rethread) &nbsp; · &nbsp; A second life for clothes

A jacket with a broken zipper might need a repair before it finds a buyer. I built a way to attach photos to a repair request, describe the damage, and let a repair partner pick up the job.

[Explore repair requests](https://github.com/VM-AX/Rethread/blob/main/backend/controllers/repairController.js) &nbsp; ↗ &nbsp; [See the data model](https://github.com/VM-AX/Rethread/blob/main/backend/models/Repair.js)

### [FlavorShare](https://github.com/VM-AX/-FlavorShare) &nbsp; · &nbsp; One cook, one vote

Back to that five-star rating. The server looks up the existing vote by **user and recipe**, replaces the five with a three, and recalculates the average. The cook gets to change their mind without getting a second vote.

[Read the rating logic](https://github.com/VM-AX/-FlavorShare/blob/main/server/controllers/ratingController.js) &nbsp; ↗ &nbsp; [Explore the recipe page](https://github.com/VM-AX/-FlavorShare/blob/main/client/src/pages/RecipeDetails.jsx)

## Java challenge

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

---

<p align="center"><strong>What edge case would you test first?</strong><br><a href="https://www.linkedin.com/in/-mohitsingh/">Tell me on LinkedIn</a> &nbsp; · &nbsp; <a href="https://github.com/VM-AX/Daily-Leetcode">Browse my solutions</a></p>

<!-- Technology icons from https://github.com/devicons/devicon. All product marks belong to their respective owners. -->
