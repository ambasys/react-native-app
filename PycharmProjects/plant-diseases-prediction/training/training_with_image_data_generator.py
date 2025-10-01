import tensorflow as tf
from tensorflow.keras import models, layers
import matplotlib.pyplot as plt
from IPython.display import HTML

from tensorflow.keras.preprocessing.image import ImageDataGenerator

IMAGE_SIZE = 256
CHANNELS = 3


train_datagen = ImageDataGenerator(
    rescale=1./255,
    horizontal_flip=True,
    rotation_range=10,
)
#split-folders --output dataset --ratio .7 .1 .2 -- PlantVillage
# run on command line to split the dataset to 70 10 and 20 %

train_generator = train_datagen.flow_from_directory(
    'dataset/train',
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=32,
    class_mode='sparse',
    # save_to_dir="AugmentedImages" ##each time we run
    #augmented image increases and is bad for hard disk
)
# print(train_generator)

# for image_batch,label_batch in train_generator:
#     # print(image_batch.shape)
#     # print(label_batch.shape)
#     print(image_batch[0])
#     break



# print(train_generator.class_indices)

class_names = list(train_generator.class_indices.keys())
# print(class_names)

validation_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=10,
    horizontal_flip=True,
)
validation_generator = validation_datagen.flow_from_directory(
    'dataset/val',
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=32,
    class_mode='sparse',
)

test_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=10,
    horizontal_flip=True,
)
test_generator = test_datagen.flow_from_directory(
    'dataset/test',
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=32,
    class_mode='sparse',
)

input_shape = (IMAGE_SIZE, IMAGE_SIZE, CHANNELS)
n_classes = 3

model = models.Sequential([
    layers.InputLayer(input_shape=input_shape),
    layers.Conv2D(32, kernel_size = (3,3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(64,  kernel_size = (3,3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(64,  kernel_size = (3,3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(n_classes, activation='softmax'),
])

model.summary()

model.compile(
    optimizer='adam',
    loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=False),
    metrics=['accuracy']
)
# 1506/32=47.0625 train step
# 215/32=6.7 validation step

history = model.fit(
    train_generator,
    steps_per_epoch=47,
    batch_size=32,
    validation_data=validation_generator,
    validation_steps=6,
    verbose=1,
    epochs=2,
)

scores = model.evaluate(test_generator)
print(scores)


acc = history.history['accuracy']
val_acc = history.history['val_accuracy']

loss = history.history['loss']
val_loss = history.history['val_loss']
EPOCHS = 2

plt.figure(figsize=(8, 8))
plt.subplot(1, 2, 1)
plt.plot(range(EPOCHS), acc, label='Training Accuracy')
plt.plot(range(EPOCHS), val_acc, label='Validation Accuracy')
plt.legend(loc='lower right')
plt.title('Training and Validation Accuracy')

plt.subplot(1, 2, 2)
plt.plot(range(EPOCHS), loss, label='Training Loss')
plt.plot(range(EPOCHS), val_loss, label='Validation Loss')
plt.legend(loc='upper right')
plt.title('Training and Validation Loss')
plt.show()

# import numpy as np
#
# for image_batch, label_batch in test_generator:
#     first_image = image_batch[0]
#     first_label = int(label_batch[0])
#
#     print("first image to predict")
#     plt.imshow(first_image)
#     print("actual label:", class_names[first_label])
#
#     batch_prediction = model.predict(image_batch)
#     print("predicted label:", class_names[np.argmax(batch_prediction[0])])
#
#     break
#
# # inference
# def predict(model, img):
#     for i in range(9):
#         img_array = tf.keras.preprocessing.image.img_to_array(img[i])
#         img_array = tf.expand_dims(img_array, 0)
#
#         predictions = model.predict(img_array)
#
#         predicted_class = class_names[np.argmax(predictions[0])]
#         confidence = round(100 * (np.max(predictions[0])), 2)
#         return predicted_class, confidence
#
#
# # Now run inference on few sample images
#
# plt.figure(figsize=(15, 15))
# for images, labels in test_generator:
#     for i in range(9):
#         ax = plt.subplot(3, 3, i + 1)
#         plt.imshow(images[i])
#
#         predicted_class, confidence = predict(model, images[i])
#         actual_class = class_names[int(labels[i])]
#
#         plt.title(f"Actual: {actual_class},\n Predicted: {predicted_class}.\n Confidence: {confidence}%")
#
#         plt.axis("off")
#     break
#
# # model.save("../potatoes.h5")