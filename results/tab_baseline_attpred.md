Results of baseline models, reported in Section 4 of the main paper.

| Backbone   | Attribute Name    | Attribute Value      | Precision   | Recall      | F-measure   |
|:-----------|:------------------|:---------------------|:------------|:------------|:------------|
| VGG16      | Cell Size         | Big                  | 83.63±1.37  | 87.48±2.24  | 85.48±0.45  |
| VGG16      | Cell Size         | Small                | 83.87±2.05  | 79.02±2.66  | 81.32±0.61  |
| VGG16      | Cell Shape        | Irregular            | 86.72±0.69  | 82.71±0.80  | 84.67±0.50  |
| VGG16      | Cell Shape        | Round                | 95.02±0.22  | 96.30±0.23  | 95.66±0.14  |
| VGG16      | Nucleus Shape     | Irregular            | 62.24±3.26  | 66.29±6.10  | 63.95±1.88  |
| VGG16      | Nucleus Shape     | Segmented-Bilobed    | 76.90±3.09  | 76.77±3.82  | 76.72±0.38  |
| VGG16      | Nucleus Shape     | Segmented-Multilobed | 66.88±0.30  | 67.15±0.34  | 67.01±0.11  |
| VGG16      | Nucleus Shape     | Unsegmented-Band     | 86.63±2.80  | 84.79±3.49  | 85.61±0.51  |
| VGG16      | Nucleus Shape     | Unsegmented-Indented | 82.85±2.79  | 80.58±2.97  | 81.64±1.27  |
| VGG16      | Nucleus Shape     | Unsegmented-Round    | 84.79±4.67  | 85.79±4.54  | 85.10±0.14  |
| VGG16      | NC Ratio          | High                 | 93.63±1.16  | 92.27±1.72  | 92.92±0.34  |
| VGG16      | NC Ratio          | Low                  | 98.94±0.23  | 99.13±0.19  | 99.03±0.03  |
| VGG16      | Chromatin Density | Densely              | 97.43±0.42  | 96.93±0.55  | 97.18±0.07  |
| VGG16      | Chromatin Density | Loosely              | 71.52±2.38  | 74.91±4.33  | 73.06±0.76  |
| VGG16      | Cytoplasm Texture | Clear                | 98.39±0.59  | 96.41±0.27  | 97.39±0.15  |
| VGG16      | Cytoplasm Texture | Frosted              | 87.20±0.59  | 93.91±2.29  | 90.41±0.77  |
| VGG16      | Cytoplasm Color   | Blue                 | 82.90±0.99  | 83.52±2.15  | 83.20±1.22  |
| VGG16      | Cytoplasm Color   | Light Blue           | 99.37±0.26  | 98.94±0.10  | 99.15±0.11  |
| VGG16      | Cytoplasm Color   | Purple Blue          | 77.70±2.54  | 79.12±2.32  | 78.35±1.08  |
| VGG16      | Cytoplasm Vacuole | No                   | 97.93±0.17  | 98.97±0.23  | 98.45±0.05  |
| VGG16      | Cytoplasm Vacuole | Yes                  | 86.43±2.31  | 75.65±2.14  | 80.63±0.57  |
| VGG16      | Granularity       | No                   | 99.34±0.06  | 99.75±0.20  | 99.55±0.09  |
| VGG16      | Granularity       | Yes                  | 99.91±0.07  | 99.77±0.02  | 99.84±0.03  |
| VGG16      | Granule Color     | Nil                  | 99.38±0.00  | 99.75±0.11  | 99.57±0.06  |
| VGG16      | Granule Color     | Pink                 | 98.46±0.10  | 99.19±0.41  | 98.82±0.15  |
| VGG16      | Granule Color     | Purple               | 98.18±1.36  | 95.37±0.14  | 96.75±0.64  |
| VGG16      | Granule Color     | Red                  | 99.86±0.06  | 99.89±0.10  | 99.87±0.03  |
| VGG16      | Granule Type      | Coarse               | 98.57±0.26  | 99.52±0.15  | 99.04±0.15  |
| VGG16      | Granule Type      | Nil                  | 99.34±0.07  | 99.59±0.17  | 99.47±0.09  |
| VGG16      | Granule Type      | Round                | 99.71±0.06  | 99.86±0.12  | 99.78±0.05  |
| VGG16      | Granule Type      | Small                | 99.70±0.16  | 99.05±0.05  | 99.37±0.09  |
| ResNet50   | Cell Size         | Big                  | 86.04±4.49  | 84.55±5.95  | 85.04±0.74  |
| ResNet50   | Cell Size         | Small                | 81.98±4.92  | 82.63±7.96  | 81.91±1.84  |
| ResNet50   | Cell Shape        | Irregular            | 86.80±2.92  | 85.81±3.65  | 86.21±0.67  |
| ResNet50   | Cell Shape        | Round                | 95.89±0.96  | 96.14±1.11  | 96.00±0.16  |
| ResNet50   | Nucleus Shape     | Irregular            | 66.30±3.70  | 63.13±3.86  | 64.51±0.37  |
| ResNet50   | Nucleus Shape     | Segmented-Bilobed    | 75.82±5.54  | 78.17±7.11  | 76.57±0.82  |
| ResNet50   | Nucleus Shape     | Segmented-Multilobed | 71.25±5.64  | 64.04±11.23 | 66.58±4.46  |
| ResNet50   | Nucleus Shape     | Unsegmented-Band     | 85.13±4.89  | 85.44±4.56  | 85.08±0.32  |
| ResNet50   | Nucleus Shape     | Unsegmented-Indented | 85.62±1.29  | 80.20±3.98  | 82.76±1.57  |
| ResNet50   | Nucleus Shape     | Unsegmented-Round    | 81.94±1.44  | 90.49±1.69  | 85.98±0.25  |
| ResNet50   | NC Ratio          | High                 | 92.17±4.43  | 95.02±2.29  | 93.48±1.34  |
| ResNet50   | NC Ratio          | Low                  | 99.31±0.31  | 98.85±0.74  | 99.08±0.23  |
| ResNet50   | Chromatin Density | Densely              | 97.36±0.29  | 96.97±0.50  | 97.16±0.11  |
| ResNet50   | Chromatin Density | Loosely              | 71.55±2.65  | 74.22±3.07  | 72.77±0.38  |
| ResNet50   | Cytoplasm Texture | Clear                | 98.59±1.07  | 96.49±0.86  | 97.52±0.31  |
| ResNet50   | Cytoplasm Texture | Frosted              | 87.63±2.25  | 94.64±4.15  | 90.92±1.34  |
| ResNet50   | Cytoplasm Color   | Blue                 | 84.09±2.99  | 84.81±3.81  | 84.35±1.11  |
| ResNet50   | Cytoplasm Color   | Light Blue           | 99.41±0.39  | 99.12±0.14  | 99.27±0.14  |
| ResNet50   | Cytoplasm Color   | Purple Blue          | 79.18±2.94  | 79.41±5.71  | 79.12±1.62  |
| ResNet50   | Cytoplasm Vacuole | No                   | 97.79±0.52  | 99.17±0.40  | 98.48±0.17  |
| ResNet50   | Cytoplasm Vacuole | Yes                  | 88.83±4.52  | 73.88±6.34  | 80.41±2.93  |
| ResNet50   | Granularity       | No                   | 99.51±0.11  | 99.38±0.40  | 99.44±0.15  |
| ResNet50   | Granularity       | Yes                  | 99.78±0.14  | 99.83±0.04  | 99.80±0.05  |
| ResNet50   | Granule Color     | Nil                  | 99.42±0.17  | 99.55±0.13  | 99.49±0.03  |
| ResNet50   | Granule Color     | Pink                 | 98.49±0.00  | 99.26±0.19  | 98.88±0.10  |
| ResNet50   | Granule Color     | Purple               | 98.27±0.38  | 95.90±0.29  | 97.07±0.31  |
| ResNet50   | Granule Color     | Red                  | 99.93±0.06  | 99.96±0.06  | 99.95±0.05  |
| ResNet50   | Granule Type      | Coarse               | 98.95±0.30  | 99.52±0.15  | 99.23±0.07  |
| ResNet50   | Granule Type      | Nil                  | 99.42±0.17  | 99.51±0.11  | 99.47±0.03  |
| ResNet50   | Granule Type      | Round                | 99.78±0.10  | 99.96±0.06  | 99.87±0.08  |
| ResNet50   | Granule Type      | Small                | 99.74±0.14  | 99.31±0.24  | 99.52±0.05  |
| ViT-B/16   | Cell Size         | Big                  | 85.41±3.11  | 84.86±4.45  | 85.00±0.76  |
| ViT-B/16   | Cell Size         | Small                | 81.89±3.50  | 81.98±5.46  | 81.74±1.13  |
| ViT-B/16   | Cell Shape        | Irregular            | 86.49±1.19  | 81.43±2.55  | 83.85±0.92  |
| ViT-B/16   | Cell Shape        | Round                | 94.68±0.66  | 96.28±0.48  | 95.47±0.15  |
| ViT-B/16   | Nucleus Shape     | Irregular            | 65.29±0.90  | 66.67±4.37  | 65.91±1.97  |
| ViT-B/16   | Nucleus Shape     | Segmented-Bilobed    | 72.36±1.16  | 78.94±1.32  | 75.50±0.87  |
| ViT-B/16   | Nucleus Shape     | Segmented-Multilobed | 70.06±1.33  | 52.79±8.80  | 59.82±5.57  |
| ViT-B/16   | Nucleus Shape     | Unsegmented-Band     | 84.79±3.88  | 84.57±4.25  | 84.53±0.43  |
| ViT-B/16   | Nucleus Shape     | Unsegmented-Indented | 83.50±1.15  | 82.26±1.17  | 82.86±0.52  |
| ViT-B/16   | Nucleus Shape     | Unsegmented-Round    | 82.29±1.24  | 87.54±3.80  | 84.78±1.12  |
| ViT-B/16   | NC Ratio          | High                 | 97.59±1.80  | 90.76±2.83  | 94.00±0.76  |
| ViT-B/16   | NC Ratio          | Low                  | 98.74±0.38  | 99.68±0.25  | 99.21±0.08  |
| ViT-B/16   | Chromatin Density | Densely              | 97.86±0.52  | 96.94±0.88  | 97.40±0.21  |
| ViT-B/16   | Chromatin Density | Loosely              | 73.02±4.71  | 79.21±5.40  | 75.73±0.93  |
| ViT-B/16   | Cytoplasm Texture | Clear                | 98.44±0.10  | 96.79±0.16  | 97.61±0.11  |
| ViT-B/16   | Cytoplasm Texture | Frosted              | 88.41±0.53  | 94.11±0.36  | 91.17±0.37  |
| ViT-B/16   | Cytoplasm Color   | Blue                 | 81.99±5.95  | 87.30±7.65  | 84.14±0.72  |
| ViT-B/16   | Cytoplasm Color   | Light Blue           | 99.45±0.09  | 99.15±0.08  | 99.30±0.01  |
| ViT-B/16   | Cytoplasm Color   | Purple Blue          | 83.24±6.72  | 75.88±10.12 | 78.69±2.09  |
| ViT-B/16   | Cytoplasm Vacuole | No                   | 98.25±0.26  | 98.86±0.50  | 98.55±0.12  |
| ViT-B/16   | Cytoplasm Vacuole | Yes                  | 86.03±5.24  | 79.46±3.16  | 82.45±0.62  |
| ViT-B/16   | Granularity       | No                   | 99.42±0.17  | 99.63±0.20  | 99.53±0.07  |
| ViT-B/16   | Granularity       | Yes                  | 99.87±0.07  | 99.80±0.06  | 99.83±0.02  |
| ViT-B/16   | Granule Color     | Nil                  | 99.43±0.17  | 99.75±0.11  | 99.59±0.03  |
| ViT-B/16   | Granule Color     | Pink                 | 98.43±0.10  | 99.53±0.19  | 98.98±0.07  |
| ViT-B/16   | Granule Color     | Purple               | 99.08±0.53  | 95.54±0.38  | 97.28±0.21  |
| ViT-B/16   | Granule Color     | Red                  | 100.00±0.00 | 99.96±0.06  | 99.98±0.03  |
| ViT-B/16   | Granule Type      | Coarse               | 98.67±0.40  | 99.71±0.00  | 99.19±0.20  |
| ViT-B/16   | Granule Type      | Nil                  | 99.43±0.17  | 99.55±0.17  | 99.49±0.03  |
| ViT-B/16   | Granule Type      | Round                | 99.89±0.00  | 99.96±0.06  | 99.93±0.03  |
| ViT-B/16   | Granule Type      | Small                | 99.80±0.09  | 99.28±0.14  | 99.54±0.05  |
| ConvNeXt-T | Cell Size         | Big                  | 85.67±0.63  | 84.86±0.95  | 85.26±0.64  |
| ConvNeXt-T | Cell Size         | Small                | 81.72±0.96  | 82.65±0.87  | 82.18±0.72  |
| ConvNeXt-T | Cell Shape        | Irregular            | 89.64±2.04  | 84.90±2.58  | 87.16±0.49  |
| ConvNeXt-T | Cell Shape        | Round                | 95.67±0.68  | 97.11±0.70  | 96.38±0.07  |
| ConvNeXt-T | Nucleus Shape     | Irregular            | 69.29±0.31  | 64.65±5.45  | 66.79±2.84  |
| ConvNeXt-T | Nucleus Shape     | Segmented-Bilobed    | 74.52±3.49  | 83.61±0.50  | 78.77±2.12  |
| ConvNeXt-T | Nucleus Shape     | Segmented-Multilobed | 78.03±3.66  | 56.94±12.65 | 64.99±7.83  |
| ConvNeXt-T | Nucleus Shape     | Unsegmented-Band     | 85.51±3.34  | 87.17±2.02  | 86.27±0.73  |
| ConvNeXt-T | Nucleus Shape     | Unsegmented-Indented | 86.68±2.45  | 83.33±2.41  | 84.92±0.66  |
| ConvNeXt-T | Nucleus Shape     | Unsegmented-Round    | 84.96±1.09  | 89.40±0.93  | 87.12±0.51  |
| ConvNeXt-T | NC Ratio          | High                 | 95.78±0.76  | 92.71±1.22  | 94.22±0.67  |
| ConvNeXt-T | NC Ratio          | Low                  | 99.00±0.16  | 99.44±0.11  | 99.22±0.09  |
| ConvNeXt-T | Chromatin Density | Densely              | 97.84±0.72  | 96.74±0.72  | 97.28±0.03  |
| ConvNeXt-T | Chromatin Density | Loosely              | 71.47±2.62  | 78.98±7.24  | 74.80±1.74  |
| ConvNeXt-T | Cytoplasm Texture | Clear                | 98.39±0.68  | 96.71±0.59  | 97.54±0.19  |
| ConvNeXt-T | Cytoplasm Texture | Frosted              | 88.17±1.60  | 93.91±2.65  | 90.92±0.80  |
| ConvNeXt-T | Cytoplasm Color   | Blue                 | 86.46±4.20  | 84.05±6.41  | 84.98±1.81  |
| ConvNeXt-T | Cytoplasm Color   | Light Blue           | 99.64±0.06  | 99.14±0.11  | 99.39±0.02  |
| ConvNeXt-T | Cytoplasm Color   | Purple Blue          | 79.94±5.12  | 84.51±6.66  | 81.84±1.39  |
| ConvNeXt-T | Cytoplasm Vacuole | No                   | 98.24±0.02  | 98.70±0.35  | 98.47±0.18  |
| ConvNeXt-T | Cytoplasm Vacuole | Yes                  | 84.15±3.56  | 79.46±0.22  | 81.71±1.67  |
| ConvNeXt-T | Granularity       | No                   | 99.51±0.11  | 99.75±0.11  | 99.63±0.10  |
| ConvNeXt-T | Granularity       | Yes                  | 99.91±0.04  | 99.83±0.04  | 99.87±0.03  |
| ConvNeXt-T | Granule Color     | Nil                  | 99.55±0.07  | 99.75±0.00  | 99.65±0.03  |
| ConvNeXt-T | Granule Color     | Pink                 | 98.63±0.21  | 99.43±0.19  | 99.03±0.03  |
| ConvNeXt-T | Granule Color     | Purple               | 98.73±0.71  | 96.17±0.51  | 97.43±0.11  |
| ConvNeXt-T | Granule Color     | Red                  | 100.00±0.00 | 100.00±0.00 | 100.00±0.00 |
| ConvNeXt-T | Granule Type      | Coarse               | 98.95±0.15  | 99.71±0.00  | 99.33±0.08  |
| ConvNeXt-T | Granule Type      | Nil                  | 99.55±0.07  | 99.67±0.07  | 99.61±0.03  |
| ConvNeXt-T | Granule Type      | Round                | 99.89±0.00  | 100.00±0.00 | 99.95±0.00  |
| ConvNeXt-T | Granule Type      | Small                | 99.84±0.05  | 99.38±0.05  | 99.61±0.00  |