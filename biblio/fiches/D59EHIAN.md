# Large batch size training of neural networks with adversarial training and second-order information



## Raw_Related_Work_A._Automatic_Image_Annotation


and large-scale image datasets for training process.


## Resume


Large batch size training of neural networks with adversarial training and second-order information

The most straightforward method to accelerate Stochastic Gradient Descent (SGD) computation is to distribute the randomly selected batch of inputs over multiple processors. To keep the distributed processors fully utilized requires commensurately growing the batch size. However, large batch training often leads to poorer generalization. A recently proposed solution for this problem is to use adaptive batch sizes in SGD. In this case, one starts with a small number of processes and scales the processes as training progresses. Two major challenges with this approach are (i) that dynamically resizing the cluster can add non-trivial overhead, in part since it is currently not supported, and (ii) that the overall speed up is limited by the initial phase with smaller batches. In this work, we address both challenges by developing a new adaptive batch size framework, with autoscaling based on the Ray framework. This allows very efficient elastic scaling with negligible resizing overhead (0.32

Adversarial Continual Learning for Multi-Domain Hippocampal Segmentation

Deep learning for medical imaging suffers from temporal and privacy-related restrictions on data availability. To still obtain viable models, continual learning aims to train in sequential order, as and when data is available. The main challenge that continual learning methods face is to prevent catastrophic forgetting, i.e., a decrease in performance on the data encountered earlier. This issue makes continuous training of segmentation models for medical applications extremely difficult. Yet, often, data from at least two different domains is available which we can exploit to train the model in a way that it disregards domain-specific information. We propose an architecture that leverages the simultaneous availability of two or more datasets to learn a disentanglement between the content and domain in an adversarial fashion. The domain-invariant content representation then lays the base for continual semantic segmentation. Our approach takes inspiration from domain adaptation and combi

Data synthesis and adversarial networks: A review and meta-analysis in cancer imaging

PDF - Adversarial Active Learning for Deep Networks: a M...

We propose a new active learning strategy designed for deep neural networks. The goal is to minimize the number of data annotation queried from an oracle during training. Previous active learning strategies scalable for deep networks were mostly based on uncertain sample selection. In this work, we focus on examples lying close to the decision boundary. Based on theoretical works on margin theory for active learning, we know that such examples may help to considerably decrease the number of annotations. While measuring the exact distance to the decision boundaries is intractable, we propose to rely on adversarial examples. We do not consider anymore them as a threat instead we exploit the information they provide on the distribution of the input space in order to approximate the distance to decision boundaries. We demonstrate empirically that adversarial active queries yield faster convergence of CNNs trained on MNIST, the Shoe-Bag and the Quick-Draw datasets.

Enhancing medical image super-resolution through generative adversarial networks and transformer-based joint feature learning


## Raw_A._Training


eural network training.

eural network training.


## Raw_End_For


Stage II: Adversarial Fine-Tuning

Stage II: Adversarial Fine-Tuning


## Raw_Data_Augmentation


A completely different solution for data augmentation is adversarial training, i.e., using two or more networks with contrasting objectives encoded in their loss functions. Li et al. [85] experimented with adversarial training and found improved model performance on original testing data enriched with adversarial instances. Following similar principles, the aforementioned GANs [47] create artificial instances from a dataset such that they retain similar characteristics to the original set. The use of GANs in medical imaging has been well documented in a survey by Yi et al. [86] and in further published studies applied to computed tomography (CT) [87], magnetic resonance imaging (MRI) [88], and X-ray [89] images. Using GAN-based data augmentation, an improvement in classification performance by 4-8% has been reported [90]. However, data warping, oversampling and adversarial training can be also used in combination, since they are not mutually exclusive: traditional handcrafted data warp


## Raw_External_Learning_Approaches:_Pre-Trained_Models


2. Perceptual fine-tuning to sharpen results using adversarial and perceptual losses.

2. Perceptual fine-tuning to sharpen results using adversarial and perceptual losses.


## Raw_Introduction


Very recently, adversarial learning [42], [43] has become increasingly popular, which enables the CNN to learn feature representations from complex data distributions, with unprecedented successes. Adversarial learning is performed based on a generative adversarial network (GAN), defined as a minimax game in which two competing players are a generator G and a discriminator D. In the game, G is trained to learn a mapping from source images x in a source domain X to target images y in the target domain Y . On the other hand, D distinguishes the generated images ŷ and the target images y with a binary label. Once well trained, GAN is able to model a high-dimensional distribution of target images. Wolterink et al. [44] proposed a unsupervised conditional GAN to optimize the nonlinear mapping from LR images to HR images, successfully enhancing the overall image quality.


## Table


Tableau: Experiments with different amounts of initial training data.


## Raw_Discussion


egarded, e.g. by using specific filters for data pre-processing or using adversarial training to punish the extraction of these features.


## Raw_Computational_Cost


Training GANs requires moderate computational cost due to adversarial learning.

Training GANs requires moderate computational cost due to adversarial learning.


## Quote


The proposed approach combines content, texture and pixel loss with adversarial loss to train a conditional GAN.

The proposed approach combines content, texture and pixel loss with adversarial loss to train a conditional GAN.

The adversarial training framework involves a primary language model and a persuasion-based adversary that generates manipulative scenarios.

Finally, we showed that the standard evaluation protocol for the Human3.6M dataset produces high-variance results and we propose a simple solution. [...] Very recent work has shown state-of-the-art results with adversarial training that contrasts model samples with real data (Gui et al., 2018). Pairing adversarial training with quaternion-parameterized kinematics is an interesting future avenue.

leveraging the temporal information using a recurrent neural network based on long short-term memory or gated recurrent units and utilizing higher level features using generative adversarial networks could be very promising approaches for future studies

This study introduces a novel approach combining adversarial training with persuasion-based scenarios to enhance model robustness.


## Raw_Reasoning_And_Model_Fine-Tuning_Implementation


to other learning models.


## Raw_B._Deep_Cycle-Consistent_Adversarial_Srct_Model


2) Adversarial Loss: For marginal matching [42], we employ adversarial losses to urge the generated images to obey the empirical distributions in the source and target domains. To improve the training quality, we apply the Wasserstein distance [56] instead of the negative log-likelihood used in [42]. Thus, we have the adversarial objective with respect to G:


## Raw_Domain_Context


As we know, training a machine learning or deep learning model requires plenty of training data with high quality [16].

As we know, training a machine learning or deep learning model requires plenty of training data with high quality [16].


## Insight


methodology: La méthode ABSA combine une adaptation du batch size fondée sur l'information de second ordre (spectre de la Hessienne) avec un entraînement adversarial robuste formulé comme un problème min-max, afin de régulariser implicitement contre la convergence vers des minima à forte courbure caractéristiques du grand batch.


## Raw_Adversarial_Learning


Generative adversarial learning was introduced by Goodfellow et al. [72], which involves training two subnetworks, one serves as a discriminator that aims to identify whether a sample is drawn from true data or generated by the generator, and the other as a generator that aims to generate samples that are not distinguishable by the discriminator. The generator and discriminator are trained as a minimax two-player game. Adversarial training has been used in many applications, including fully-supervised image segmentation [196]- [198], semi-supervised segmentation [103], [105], [187], [199]- [203], and domain adaptive segmentation [11], [41], [204]- [207]. For semi-supervised segmentation tasks, a straightforward strategy [208], [209] is to augment the standard segmentation (the generator) with a discriminator network designed to distinguish between the predicted segmentation and the ground truths and choose reliable pseudo labels on the unlabeled data. Zhang et al. [209] applied adversa