#include <stdio.h>
#define STB_IMAGE_IMPLEMENTATION
#include <https://raw.githubusercontent.com/nothings/stb/master/stb_image.h>

int main(void)
{
    int width, height, channels;
    unsigned char *img = stbi_load("example/example.png", &width, &height, &channels, 0);
    if(img == NULL) {
        printf("Failed to load image!\n");
        return 1;
    }

    printf("Image loaded: %dx%d, %d channels\n", width, height, channels);
    stbi_image_free(img);
    return 0;
}
