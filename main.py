# Bu kodni yozish uchun Python dasturlash tili kerak emas, balki HTML, CSS va JavaScript kerak.
# Agar siz HTML, CSS va JavaScript bilan tanishmasangiz, bu kod ishlamaydi.

# HTML
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Responsive Navigation Bar</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/tailwindcss@2.2.19/dist/tailwind.min.css">
</head>
<body>
    <nav class="bg-gray-800 text-white p-4 flex justify-between items-center">
        <a href="#" class="text-2xl font-bold">Logo</a>
        <button class="md:hidden bg-gray-700 hover:bg-gray-600 text-white font-bold py-2 px-4 rounded" id="menu-toggle">
            Menu
        </button>
        <ul class="md:flex md:items-center md:justify-between hidden">
            <li class="md:mr-6">
                <a href="#" class="hover:text-gray-300">Home</a>
            </li>
            <li class="md:mr-6">
                <a href="#" class="hover:text-gray-300">About</a>
            </li>
            <li class="md:mr-6">
                <a href="#" class="hover:text-gray-300">Contact</a>
            </li>
        </ul>
    </nav>

    <script>
        const menuToggle = document.getElementById('menu-toggle');
        const navMenu = document.querySelector('.hidden');

        menuToggle.addEventListener('click', () => {
            navMenu.classList.toggle('hidden');
        });
    </script>
</body>
</html>
