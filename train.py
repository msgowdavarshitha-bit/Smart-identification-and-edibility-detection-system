import argparse
import os
import random
from pathlib import Path
from typing import List, Tuple

import matplotlib.pyplot as plt
import numpy as np
import tensorflow as tf


def list_images_and_labels(dataset_root: Path) -> Tuple[List[Path], List[int], List[str]]:
	"""Walk `dataset_root` where each subdirectory is a class. Return file paths, integer labels, and class names.

	Args:
		dataset_root: Path to root directory containing one subdirectory per class.

	Returns:
		(file_paths, labels, class_names)
	"""
	if not dataset_root.exists() or not dataset_root.is_dir():
		raise FileNotFoundError(f"Dataset root not found or not a directory: {dataset_root}")

	# Class names are subdirectories (non-hidden) with at least one image
	class_names = sorted([
		p.name for p in dataset_root.iterdir()
		if p.is_dir() and not p.name.startswith(".")
	])
	if not class_names:
		raise ValueError(f"No class subdirectories found under {dataset_root}")

	image_paths: List[Path] = []
	labels: List[int] = []
	valid_exts = {".jpg", ".jpeg", ".png", ".bmp", ".gif"}
	for label_index, class_name in enumerate(class_names):
		class_dir = dataset_root / class_name
		for root, _, files in os.walk(class_dir):
			for fname in files:
				ext = os.path.splitext(fname)[1].lower()
				if ext in valid_exts:
					image_paths.append(Path(root) / fname)
					labels.append(label_index)

	if not image_paths:
		raise ValueError(f"No images found under {dataset_root}")

	return image_paths, labels, class_names


def split_indices(num_items: int, train_frac: float, val_frac: float, seed: int) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
	"""Split indices into train/val/test according to fractions.

	The remaining fraction after train and val becomes test.
	"""
	assert 0.0 < train_frac < 1.0
	assert 0.0 <= val_frac < 1.0
	assert train_frac + val_frac < 1.0

	rng = np.random.RandomState(seed)
	indices = np.arange(num_items)
	rng.shuffle(indices)

	n_train = int(num_items * train_frac)
	n_val = int(num_items * val_frac)

	train_idx = indices[:n_train]
	val_idx = indices[n_train:n_train + n_val]
	test_idx = indices[n_train + n_val:]
	return train_idx, val_idx, test_idx


def build_datasets(
	image_paths: List[Path],
	labels: List[int],
	class_names: List[str],
	image_size: Tuple[int, int],
	batch_size: int,
	train_frac: float,
	val_frac: float,
	seed: int,
) -> Tuple[tf.data.Dataset, tf.data.Dataset, tf.data.Dataset, List[str]]:
	"""Create tf.data datasets for train/val/test with preprocessing."""

	train_idx, val_idx, test_idx = split_indices(len(image_paths), train_frac, val_frac, seed)

	def select(items, idx):
		return [items[i] for i in idx]

	train_paths = select(image_paths, train_idx)
	train_labels = select(labels, train_idx)
	val_paths = select(image_paths, val_idx)
	val_labels = select(labels, val_idx)
	test_paths = select(image_paths, test_idx)
	test_labels = select(labels, test_idx)

	AUTOTUNE = tf.data.AUTOTUNE
	height, width = image_size

	def load_image(path: tf.Tensor, label: tf.Tensor) -> Tuple[tf.Tensor, tf.Tensor]:
		image_bytes = tf.io.read_file(path)
		image = tf.io.decode_image(image_bytes, channels=3, expand_animations=False)
		image = tf.image.resize(image, [height, width], method=tf.image.ResizeMethod.BILINEAR, antialias=True)
		image = tf.cast(image, tf.float32) / 255.0
		return image, label

	def make_ds(paths: List[Path], y: List[int], shuffle: bool) -> tf.data.Dataset:
		paths_ds = tf.data.Dataset.from_tensor_slices([str(p) for p in paths])
		labels_ds = tf.data.Dataset.from_tensor_slices(tf.cast(y, tf.int32))
		ds = tf.data.Dataset.zip((paths_ds, labels_ds))
		ds = ds.map(load_image, num_parallel_calls=AUTOTUNE)
		if shuffle:
			ds = ds.shuffle(buffer_size=min(len(paths) * 2, 10000), seed=seed, reshuffle_each_iteration=True)
		ds = ds.batch(batch_size)
		ds = ds.prefetch(AUTOTUNE)
		return ds

	train_ds = make_ds(train_paths, train_labels, shuffle=True)
	val_ds = make_ds(val_paths, val_labels, shuffle=False)
	test_ds = make_ds(test_paths, test_labels, shuffle=False)

	return train_ds, val_ds, test_ds, class_names


def build_model(input_shape: Tuple[int, int, int], num_classes: int) -> tf.keras.Model:
	"""Build a CNN model with data augmentation and dropout."""
	data_augmentation = tf.keras.Sequential([
		tf.keras.layers.RandomFlip("horizontal"),
		tf.keras.layers.RandomRotation(0.1),
		tf.keras.layers.RandomZoom(0.1),
	], name="data_augmentation")

	model = tf.keras.Sequential([
		tf.keras.layers.Input(shape=input_shape),
		data_augmentation,
		tf.keras.layers.Conv2D(32, 3, padding="same", activation="relu"),
		tf.keras.layers.Conv2D(32, 3, padding="same", activation="relu"),
		tf.keras.layers.MaxPooling2D(),
		tf.keras.layers.Dropout(0.25),

		tf.keras.layers.Conv2D(64, 3, padding="same", activation="relu"),
		tf.keras.layers.Conv2D(64, 3, padding="same", activation="relu"),
		tf.keras.layers.MaxPooling2D(),
		tf.keras.layers.Dropout(0.25),

		tf.keras.layers.Conv2D(128, 3, padding="same", activation="relu"),
		tf.keras.layers.Conv2D(128, 3, padding="same", activation="relu"),
		tf.keras.layers.MaxPooling2D(),
		tf.keras.layers.Dropout(0.3),

		tf.keras.layers.Flatten(),
		tf.keras.layers.Dense(256, activation="relu"),
		tf.keras.layers.Dropout(0.5),
		tf.keras.layers.Dense(num_classes, activation="softmax"),
	])

	model.compile(
		optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
		loss=tf.keras.losses.SparseCategoricalCrossentropy(),
		metrics=["accuracy"],
	)
	return model


def build_transfer_model(
	backbone: str,
	input_shape: Tuple[int, int, int],
	num_classes: int,
	base_trainable: bool,
	learning_rate: float,
) -> tf.keras.Model:
	"""Build a transfer learning model using a pretrained backbone.

	Supports "mobilenetv2" and "efficientnetb0".
	"""
	backbone = backbone.lower()
	if backbone == "mobilenetv2":
		from tensorflow.keras.applications import MobileNetV2
		from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
		base_model = MobileNetV2(include_top=False, input_shape=input_shape, weights="imagenet")
	elif backbone == "efficientnetb0":
		from tensorflow.keras.applications import EfficientNetB0
		from tensorflow.keras.applications.efficientnet import preprocess_input
		base_model = EfficientNetB0(include_top=False, input_shape=input_shape, weights="imagenet")
	else:
		raise ValueError(f"Unsupported backbone: {backbone}")

	base_model.trainable = base_trainable

	data_augmentation = tf.keras.Sequential([
		tf.keras.layers.RandomFlip("horizontal"),
		tf.keras.layers.RandomRotation(0.1),
		tf.keras.layers.RandomZoom(0.1),
	], name="data_augmentation")

	inputs = tf.keras.Input(shape=input_shape)
	x = data_augmentation(inputs)
	x = tf.keras.layers.Lambda(preprocess_input, name="preprocess_input")(x)
	x = base_model(x, training=False)
	x = tf.keras.layers.GlobalAveragePooling2D()(x)
	x = tf.keras.layers.Dropout(0.3)(x)
	outputs = tf.keras.layers.Dense(num_classes, activation="softmax")(x)
	model = tf.keras.Model(inputs, outputs)

	model.compile(
		optimizer=tf.keras.optimizers.Adam(learning_rate=learning_rate),
		loss=tf.keras.losses.SparseCategoricalCrossentropy(),
		metrics=["accuracy"],
	)
	return model


def plot_history(history: tf.keras.callbacks.History, out_path: Path) -> None:
	"""Plot training/validation accuracy and loss curves and save to file."""
	metrics = history.history
	epochs = range(1, len(metrics["loss"]) + 1)

	plt.figure(figsize=(10, 4))
	plt.subplot(1, 2, 1)
	plt.plot(elems := list(epochs), metrics["accuracy"], label="train_acc")
	plt.plot(elems, metrics.get("val_accuracy", []), label="val_acc")
	plt.xlabel("Epoch")
	plt.ylabel("Accuracy")
	plt.legend()
	plt.title("Accuracy")

	plt.subplot(1, 2, 2)
	plt.plot(elems, metrics["loss"], label="train_loss")
	plt.plot(elems, metrics.get("val_loss", []), label="val_loss")
	plt.xlabel("Epoch")
	plt.ylabel("Loss")
	plt.legend()
	plt.title("Loss")

	plt.tight_layout()
	plt.savefig(out_path)
	plt.close()


def visualize_sample_predictions(
	model: tf.keras.Model,
	test_ds: tf.data.Dataset,
	class_names: List[str],
	image_size: Tuple[int, int],
	output_path: Path,
	num_images: int = 16,
) -> None:
	"""Run predictions on a few test images and save a grid visualization."""
	images_list = []
	labels_list = []
	for batch_images, batch_labels in test_ds.take(max(1, (num_images + 15) // 16)):
		for i in range(batch_images.shape[0]):
			images_list.append(batch_images[i].numpy())
			labels_list.append(int(batch_labels[i].numpy()))
			if len(images_list) >= num_images:
				break
		if len(images_list) >= num_images:
			break

	if not images_list:
		return

	images_arr = np.stack(images_list, axis=0)
	preds = model.predict(images_arr, verbose=0)
	pred_labels = preds.argmax(axis=1)

	rows = int(np.ceil(num_images / 4))
	cols = 4
	plt.figure(figsize=(cols * 3, rows * 3))
	for idx in range(len(images_arr)):
		plt.subplot(rows, cols, idx + 1)
		plt.imshow(images_arr[idx])
		true_name = class_names[labels_list[idx]]
		pred_name = class_names[pred_labels[idx]]
		color = "green" if labels_list[idx] == pred_labels[idx] else "red"
		plt.title(f"T: {true_name}\nP: {pred_name}", color=color, fontsize=9)
		plt.axis("off")
	plt.tight_layout()
	plt.savefig(output_path)
	plt.close()


def parse_args() -> argparse.Namespace:
	parser = argparse.ArgumentParser(description="Train a CNN to classify fruits.")
	parser.add_argument("--data_dir", type=str, default=str(Path("fruits_datasets") / "fruits-360_100x100" / "fruits-360" / "Training"),
		help="Path to dataset root containing class subfolders. Images will be randomly split into train/val/test.")
	parser.add_argument("--image_size", type=int, nargs=2, default=[100, 100], help="Image size as two integers: height width")
	parser.add_argument("--batch_size", type=int, default=64, help="Batch size")
	parser.add_argument("--epochs", type=int, default=15, help="Number of training epochs")
	parser.add_argument("--train_frac", type=float, default=0.75, help="Training fraction of the whole dataset")
	parser.add_argument("--val_frac", type=float, default=0.15, help="Validation fraction of the whole dataset")
	parser.add_argument("--seed", type=int, default=42, help="Random seed for reproducibility")
	parser.add_argument("--model_out", type=str, default="fruit_cnn.keras", help="File path to save the trained Keras model")
	parser.add_argument("--plots_dir", type=str, default="training_artifacts", help="Directory to save plots and artifacts")
	# Transfer learning options
	parser.add_argument("--backbone", type=str, default="none", choices=["none", "mobilenetv2", "efficientnetb0"], help="Pretrained backbone to use")
	parser.add_argument("--freeze_base_epochs", type=int, default=5, help="Epochs with backbone frozen")
	parser.add_argument("--fine_tune_epochs", type=int, default=0, help="Additional epochs to fine-tune (unfreeze) the backbone")
	parser.add_argument("--fine_tune_at", type=int, default=None, help="For fine-tuning, unfreeze from this layer index in the backbone (inclusive)")
	parser.add_argument("--learning_rate", type=float, default=1e-3, help="Initial learning rate")
	parser.add_argument("--fine_tune_lr", type=float, default=1e-4, help="Learning rate during fine-tuning phase")
	return parser.parse_args()


def main() -> None:
	args = parse_args()
	data_dir = Path(args.data_dir)
	image_size = (int(args.image_size[0]), int(args.image_size[1]))
	batch_size = int(args.batch_size)
	epochs = int(args.epochs)
	train_frac = float(args.train_frac)
	val_frac = float(args.val_frac)
	seed = int(args.seed)
	model_out = Path(args.model_out)
	plots_dir = Path(args.plots_dir)
	plots_dir.mkdir(parents=True, exist_ok=True)

	print(f"Loading dataset from: {data_dir}")
	image_paths, labels, class_names = list_images_and_labels(data_dir)
	print(f"Found {len(class_names)} classes and {len(image_paths)} images.")

	train_ds, val_ds, test_ds, class_names = build_datasets(
		image_paths=image_paths,
		labels=labels,
		class_names=class_names,
		image_size=image_size,
		batch_size=batch_size,
		train_frac=train_frac,
		val_frac=val_frac,
		seed=seed,
	)

	input_shape = (image_size[0], image_size[1], 3)
	if str(getattr(args, "backbone", "none")).lower() != "none":
		# Recommend larger size for backbones
		if image_size[0] < 160 or image_size[1] < 160:
			print("[Info] For transfer learning, consider --image_size 224 224 for better accuracy.")
		model = build_transfer_model(
			backbone=args.backbone,
			input_shape=input_shape,
			num_classes=len(class_names),
			base_trainable=False,
			learning_rate=float(args.learning_rate),
		)
		model.summary()

		callbacks = [
			tf.keras.callbacks.EarlyStopping(monitor="val_accuracy", patience=5, restore_best_weights=True),
		]

		# Phase 1: train top layers with frozen base
		freeze_epochs = int(getattr(args, "freeze_base_epochs", 5))
		history1 = model.fit(
			train_ds,
			validation_data=val_ds,
			epochs=freeze_epochs,
			callbacks=callbacks,
		)

		# Phase 2: optionally fine-tune the backbone
		fine_tune_epochs = int(getattr(args, "fine_tune_epochs", 0))
		if fine_tune_epochs > 0:
			# Unfreeze from a layer index if provided
			base_model = None
			for layer in model.layers:
				if hasattr(layer, "name") and layer.name in ("MobilenetV2", "mobilenetv2_1.00_224", "efficientnetb0"):
					base_model = layer
					break
			if base_model is None:
				# Fallback: find first layer with weights and many layers
				for layer in model.layers:
					if hasattr(layer, "trainable_variables") and len(layer.weights) > 0:
						base_model = layer
						break
			if base_model is not None:
				base_model.trainable = True
				fine_tune_at = getattr(args, "fine_tune_at", None)
				if fine_tune_at is not None and hasattr(base_model, "layers"):
					for l_index, l in enumerate(base_model.layers):
						l.trainable = (l_index >= fine_tune_at)
				# Re-compile with lower LR
				model.compile(
					optimizer=tf.keras.optimizers.Adam(learning_rate=float(getattr(args, "fine_tune_lr", 1e-4))),
					loss=tf.keras.losses.SparseCategoricalCrossentropy(),
					metrics=["accuracy"],
				)
				history2 = model.fit(
					train_ds,
					validation_data=val_ds,
					epochs=fine_tune_epochs,
					callbacks=callbacks,
				)
				# Merge histories for plotting
				for k, v in list(history2.history.items()):
					if k in history1.history:
						history1.history[k].extend(v)
					else:
						history1.history[k] = v
			history = history1
		else:
			history = history1
	else:
		model = build_model(input_shape=input_shape, num_classes=len(class_names))
		model.summary()

		callbacks = [
			tf.keras.callbacks.EarlyStopping(monitor="val_accuracy", patience=5, restore_best_weights=True),
		]

		history = model.fit(
			train_ds,
			validation_data=val_ds,
			epochs=epochs,
			callbacks=callbacks,
		)

	plot_path = plots_dir / "training_curves.png"
	plot_history(history, plot_path)
	print(f"Saved training curves to: {plot_path}")

	print("Evaluating on test set...")
	test_loss, test_acc = model.evaluate(test_ds, verbose=1)
	print(f"Test loss: {test_loss:.4f} | Test accuracy: {test_acc:.4f}")

	print(f"Saving model to: {model_out}")
	model.save(model_out)

	preds_plot_path = plots_dir / "sample_predictions.png"
	visualize_sample_predictions(model, test_ds, class_names, image_size, preds_plot_path, num_images=16)
	print(f"Saved sample predictions to: {preds_plot_path}")

	# Save class names for later inference scripts
	classes_txt = plots_dir / "class_names.txt"
	with open(classes_txt, "w", encoding="utf-8") as f:
		for name in class_names:
			f.write(name + "\n")
	print(f"Saved class names to: {classes_txt}")


if __name__ == "__main__":
	# Improve determinism across runs (note: may reduce performance)
	os.environ["PYTHONHASHSEED"] = "0"
	random.seed(0)
	np.random.seed(0)
	tf.random.set_seed(0)
	main()


