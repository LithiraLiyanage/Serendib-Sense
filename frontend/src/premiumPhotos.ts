export const photos = [
  {
    "id": "sigiriya",
    "title": "Sigiriya",
    "category": "Ancient heritage",
    "author": "Gayomiw",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Sigiriya_Rock_Fortress_View_from_Pidurangala_Rock.jpg",
    "remote": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/8e/Sigiriya_Rock_Fortress_View_from_Pidurangala_Rock.jpg/1280px-Sigiriya_Rock_Fortress_View_from_Pidurangala_Rock.jpg",
    "original": "https://upload.wikimedia.org/wikipedia/commons/8/8e/Sigiriya_Rock_Fortress_View_from_Pidurangala_Rock.jpg",
    "position": "38% center"
  },
  {
    "id": "ella",
    "title": "Nine Arch Bridge, Ella",
    "category": "Hill country",
    "author": "Dilshan255",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Nine_Arch_Bridge_in_Ella.jpg",
    "remote": "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/db/Nine_Arch_Bridge_in_Ella.jpg/1280px-Nine_Arch_Bridge_in_Ella.jpg",
    "original": "https://upload.wikimedia.org/wikipedia/commons/d/db/Nine_Arch_Bridge_in_Ella.jpg",
    "position": "center"
  },
  {
    "id": "mirissa",
    "title": "Coconut Tree Hill, Mirissa",
    "category": "Coastal escapes",
    "author": "briandemel",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Coconut_Tree_Hill.jpg",
    "remote": "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b0/Coconut_Tree_Hill.jpg/1280px-Coconut_Tree_Hill.jpg",
    "original": "https://upload.wikimedia.org/wikipedia/commons/b/b0/Coconut_Tree_Hill.jpg",
    "position": "center 55%"
  },
  {
    "id": "galle",
    "title": "Galle Lighthouse",
    "category": "Coastal heritage",
    "author": "Philip Nalangan",
    "license": "CC BY 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by/4.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Galle_Lighthouse_1.jpg",
    "remote": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/ce/Galle_Lighthouse_1.jpg/1280px-Galle_Lighthouse_1.jpg",
    "original": "https://upload.wikimedia.org/wikipedia/commons/c/ce/Galle_Lighthouse_1.jpg",
    "position": "center"
  },
  {
    "id": "yala",
    "title": "Yala National Park",
    "category": "Wildlife",
    "author": "Chamal N",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Sri_Lankan_Elephant_in_Yala.jpg",
    "remote": "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/bd/Sri_Lankan_Elephant_in_Yala.jpg/1280px-Sri_Lankan_Elephant_in_Yala.jpg",
    "original": "https://upload.wikimedia.org/wikipedia/commons/b/bd/Sri_Lankan_Elephant_in_Yala.jpg",
    "position": "center 50%"
  },
  {
    "id": "kandy",
    "title": "Temple of the Tooth, Kandy",
    "category": "Living heritage",
    "author": "Thimuth",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Kandy_Sri_Lanka_Temple_of_the_tooth.jpg",
    "remote": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6f/Kandy_Sri_Lanka_Temple_of_the_tooth.jpg/1280px-Kandy_Sri_Lanka_Temple_of_the_tooth.jpg",
    "original": "https://upload.wikimedia.org/wikipedia/commons/6/6f/Kandy_Sri_Lanka_Temple_of_the_tooth.jpg",
    "position": "center"
  },
  {
    "id": "tea",
    "title": "Nuwara Eliya tea country",
    "category": "Highland landscapes",
    "author": "Praveenper97",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Tea_Plantations_in_Sri_Lanka.jpg",
    "remote": "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e9/Tea_Plantations_in_Sri_Lanka.jpg/1280px-Tea_Plantations_in_Sri_Lanka.jpg",
    "original": "https://upload.wikimedia.org/wikipedia/commons/e/e9/Tea_Plantations_in_Sri_Lanka.jpg",
    "position": "center"
  },
  {
    "id": "dambulla",
    "title": "Dambulla Cave Temple",
    "category": "Sacred heritage",
    "author": "Kaushiru90",
    "license": "CC BY-SA 4.0",
    "licenseUrl": "https://creativecommons.org/licenses/by-sa/4.0/",
    "source": "https://commons.wikimedia.org/wiki/File:Dambulla_Cave_temple.jpg",
    "remote": "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0b/Dambulla_Cave_temple.jpg/1280px-Dambulla_Cave_temple.jpg",
    "original": "https://upload.wikimedia.org/wikipedia/commons/0/0b/Dambulla_Cave_temple.jpg",
    "position": "center"
  }
] as const

export type TravelPhoto = (typeof photos)[number]
