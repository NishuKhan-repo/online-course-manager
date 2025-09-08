module.exports = {
  content: [
    "./templates/**/*.{html,js}",
    "./**/templates/**/*.{html,js}",
  ],
  daisyui: {
    themes: [
      "light",
      "dark",
      "cupcake",
      {
        mytheme: {
          "primary": "#D6A99D",
          "secondary": "#FBF3D5",
          "accent": "#D6DAC8",
          "neutral": "#2a323c",
          "base-100": "#ffffff",
        },
      },
      "corporate",
      "synthwave",
      "retro",
      "cyberpunk",
      "valentine",
    ],
  },
}

