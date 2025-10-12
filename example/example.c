#include <stdio.h>
#define STB_IMAGE_IMPLEMENTATION
#include <https://raw.githubusercontent.com/nothings/stb/master/stb_image.h>

int main(void)
{
#ifdef file:example/example.png
  int width, height, channels;
  unsigned char *img = stbi_load("example/example.png", &width, &height, &channels, 0);
  if(img == NULL) {
      printf("Failed to load image!\n");
      return 1;
  }

  printf("Image loaded: %dx%d, %d channels\n", width, height, channels);
  stbi_image_free(img);
#else
  printf("File 'example/example.png' not found. Running fallback code.\n");
  printf("Hello, World!\n");
#endif
  return 0;
}
