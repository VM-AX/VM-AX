<p align="center"><img src="./profile/signal.gif" width="100%" alt="Two halftone hands reach across a black background with a subtle digital glitch."></p>

<p align="center"><img src="./profile/shell.svg" width="100%" alt="I’m Mohit Singh, a full-stack developer. I build React apps and Node.js APIs with MongoDB, practice algorithms in Java and explore AI tools. I’m learning data structures, algorithms and system design."></p>

<p align="center"><a href="#projects">Projects</a> &nbsp; · &nbsp; <a href="#languages-and-activity">Activity</a> &nbsp; · &nbsp; <a href="#achievements--badges">Badges</a> &nbsp; · &nbsp; <a href="#contacts">Contacts</a></p>

<h2 align="center">Skills</h2>

<p align="center"><img src="./profile/skills.svg" width="100%" alt="Languages, frontend, backend and tools including JavaScript, Java, C++, React, Node.js, Express, MongoDB, Git and GitHub."></p>

<h2 align="center">Projects</h2>

<table>
  <tr>
    <td width="50%" valign="top" align="center">
      <a href="https://resume--roaster.vercel.app/"><img width="100%" src="https://raw.githubusercontent.com/VM-AX/ai-resume-roaster/main/images/home.png" alt="Resume Roaster preview"/></a>
      <h3><a href="https://github.com/VM-AX/ai-resume-roaster">Resume Roaster</a></h3>
      <p>Check a résumé against a job listing, rewrite weak bullets and compare drafts.</p>
      <p><img src="./profile/roast-tech.svg" width="142" alt="React, Node.js, MongoDB and Vite"/></p>
      <a href="https://github.com/VM-AX/ai-resume-roaster"><img src="./profile/source.svg" width="105" alt="View Resume Roaster code"/></a>
      <a href="https://resume--roaster.vercel.app/"><img src="./profile/demo.svg" width="105" alt="Open live demo"/></a>
    </td>
    <td width="50%" valign="top" align="center">
      <a href="https://rethreadd.vercel.app/"><img width="100%" src="./profile/repair.svg" alt="ReThread preview"/></a>
      <h3><a href="https://github.com/VM-AX/Rethread">ReThread</a></h3>
      <p>Buy and sell secondhand clothing, bid on pieces or book a repair.</p>
      <p><img src="./profile/thread-tech.svg" width="142" alt="React, Tailwind CSS, Express and MongoDB"/></p>
      <a href="https://github.com/VM-AX/Rethread"><img src="./profile/source.svg" width="105" alt="View ReThread code"/></a>
      <a href="https://rethreadd.vercel.app/"><img src="./profile/demo.svg" width="105" alt="Open live demo"/></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top" align="center">
      <a href="https://flavor-share-drab.vercel.app/"><img width="100%" src="./profile/recipes.svg" alt="FlavorShare preview"/></a>
      <h3><a href="https://github.com/VM-AX/-FlavorShare">FlavorShare</a></h3>
      <p>Search recipes, share a dish with photos and rate what you cook.</p>
      <p><img src="./profile/food-tech.svg" width="142" alt="JavaScript, React, Node.js and MongoDB"/></p>
      <a href="https://github.com/VM-AX/-FlavorShare"><img src="./profile/source.svg" width="105" alt="View FlavorShare code"/></a>
      <a href="https://flavor-share-drab.vercel.app/"><img src="./profile/demo.svg" width="105" alt="Open live demo"/></a>
    </td>
    <td width="50%" valign="top" align="center">
      <a href="#java-challenge"><img width="100%" src="./profile/spiral.svg" alt="Daily LeetCode preview"/></a>
      <h3><a href="https://github.com/VM-AX/Daily-Leetcode">Daily LeetCode</a></h3>
      <p>Explore my Java and C++ solutions, from array problems to spiral traversal.</p>
      <p><img src="./profile/daily-tech.svg" width="142" alt="Java, C++, Git and GitHub"/></p>
      <a href="https://github.com/VM-AX/Daily-Leetcode"><img src="./profile/source.svg" width="105" alt="View Daily LeetCode code"/></a>
      <a href="#java-challenge"><img src="./profile/try.svg" width="105" alt="Try the Java challenge"/></a>
    </td>
  </tr>
</table>

<details>
<summary><strong>Inside the code</strong></summary>

- **Resume Roaster** · [Compare drafts word by word](https://github.com/VM-AX/ai-resume-roaster/blob/main/backend/src/services/diffService.js) and [render the changes](https://github.com/VM-AX/ai-resume-roaster/blob/main/ai-resume-checker-ui-boilerplate-code/src/components/resume/DiffView.jsx).
- **ReThread** · Follow a [repair request](https://github.com/VM-AX/Rethread/blob/main/backend/controllers/repairController.js) from the buyer to the repair partner.
- **FlavorShare** · See how [changing a rating](https://github.com/VM-AX/-FlavorShare/blob/main/server/controllers/ratingController.js) updates the average without counting one cook twice.
- **Daily LeetCode** · [Traverse a spiral](https://github.com/VM-AX/Daily-Leetcode/blob/main/0054-spiral-matrix/0054-spiral-matrix.java) by tracking four shrinking boundaries.

</details>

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

<h2 align="center">Languages and activity</h2>

<p align="center"><a href="https://github.com/VM-AX?tab=repositories"><img width="100%" src="./profile/activity.svg" alt="Daily GitHub analytics for VM-AX. Language radar, code percentages, repositories, commits in the last year, pull requests stars and a commit calendar."></a></p>

<details>
<summary>How these numbers update</summary>

[GitHub Actions](https://github.com/VM-AX/VM-AX/actions/workflows/profile.yml) checks my public, non-fork repositories daily. Language shares come from the bytes GitHub attributes to each language, excluding this profile. The radar uses a logarithmic scale so smaller languages stay visible.

Commits cover the last 365 days on default branches, by UTC commit date. Brighter squares mean more commits on that day. Pull requests count those I’ve opened in public repositories. Stars are the ones my public, non-fork repositories have received.

</details>

<h2 align="center">Achievements &amp; Badges</h2>

```console
❯ holopin --show-badges
```

[![An image of @vmax's Holopin badges, which is a link to view their full Holopin profile](https://holopin.me/vmax)](https://holopin.io/@vmax)

<h2 align="center">Contacts</h2>

<p align="center">
  <a href="https://www.linkedin.com/in/-mohitsingh/"><img src="./profile/linkedin.svg" height="34" alt="LinkedIn"></a>
  &nbsp;<a href="https://www.instagram.com/_vmax__/"><img src="./profile/instagram.svg" height="34" alt="Instagram"></a>
  &nbsp;<a href="https://github.com/VM-AX?tab=repositories"><img src="./profile/github.svg" height="34" alt="GitHub"></a>
</p>

<p align="center"><img src="./profile/logout.svg" width="100%" alt="Thanks for stopping by. Connection closed."></p>

<!-- Technology marks from https://github.com/devicons/devicon. Each brand belongs to its respective owner. -->
