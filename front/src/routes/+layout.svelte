<script lang="ts">
	import { page } from '$app/stores';
</script>

<div class="app">
	<nav>
		<div class="nav-container">
			<h2>IoT Dashboard</h2>
			<ul>
				<li>
					<a href="/" class:active={$page.url.pathname === '/'}> Accueil </a>
				</li>
				<li>
					<a href="/capteurs" class:active={$page.url.pathname === '/capteurs'}> Capteurs </a>
				</li>
				<li>
					<a href="/graphiques" class:active={$page.url.pathname === '/graphiques'}> Graphiques </a>
				</li>
				<li>
					<a href="/compteur" class:active={$page.url.pathname === '/compteur'}> Compteur </a>
				</li>
			</ul>
		</div>
	</nav>
	<main>
		<slot />
	</main>
</div>

<style>
	:global(body) {
		margin: 0;
		padding: 0;
		font-family:
			system-ui,
			-apple-system,
			sans-serif;
	}

	.app {
		min-height: 100vh;
	}

	nav {
		background-color: #c1272d;
		padding: 0;
		box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
	}

	.nav-container {
		max-width: 1200px;
		margin: 0 auto;
		padding: 1rem 2rem;
		display: flex;
		justify-content: space-between;
		align-items: center;
	}

	h2 {
		margin: 0;
		color: white;
		font-size: 1.5rem;
	}

	ul {
		list-style: none;
		margin: 0;
		padding: 0;
		display: flex;
		gap: 2rem;
	}

	a {
		color: #ecf0f1;
		text-decoration: none;
		padding: 0.5rem 1rem;
		border-radius: 4px;
		transition: all 0.2s;
		font-weight: 500;
	}

	a:hover {
		background-color: #a01f24;
	}

	a.active {
		background-color: #006233;
		color: white;
	}

	main {
		max-width: 1200px;
		margin: 0 auto;
		padding: 2rem;
	}
</style>
