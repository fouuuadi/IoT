<script lang="ts">
	let count = 0;

	function increment() {
		count += 1;
	}

	function decrement() {
		count -= 1;
	}

	function reset() {
		count = 0;
	}
</script>

<div class="container">
	<h1>Compteur</h1>
	<div class="counter-display">{count}</div>
	<div class="buttons">
		<button on:click={decrement}>-</button>
		<button on:click={reset}>Reset</button>
		<button on:click={increment}>+</button>
	</div>
</div>

<style>
	.container {
		display: flex;
		flex-direction: column;
		align-items: center;
		justify-content: center;
		min-height: calc(100vh - 200px);
		padding: 2rem;
	}

	h1 {
		font-size: 2.5rem;
		margin-bottom: 2rem;
		color: #c1272d;
	}

	.counter-display {
		font-size: 5rem;
		font-weight: bold;
		margin-bottom: 2rem;
		color: #006233;
		min-width: 200px;
		text-align: center;
	}

	.buttons {
		display: flex;
		gap: 1rem;
	}

	button {
		font-size: 1.5rem;
		padding: 1rem 2rem;
		border: none;
		border-radius: 8px;
		background-color: #c1272d;
		color: white;
		cursor: pointer;
		transition: all 0.2s;
		font-weight: bold;
		min-width: 80px;
	}

	button:hover {
		background-color: #006233;
		transform: scale(1.05);
	}

	button:active {
		transform: scale(0.95);
	}
</style>
