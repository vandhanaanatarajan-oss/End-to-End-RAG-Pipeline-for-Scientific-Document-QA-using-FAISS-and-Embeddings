# Gold set review sheet

Questions: 53  |  draft: 53  |  flagged for visual verification: 10

Pages are 1-based PDF page indices (not printed page numbers). `direct` = the page answers the question; `partial` = related/supporting.

## q001 [comparison] What is the difference between the forward and reverse diffusion process?  ⚠ NEEDS VISUAL CHECK
status: **draft**  |  origin: readme_seed
- **WK08 p.14** (direct): “1.the forward diffusion process corrupts a datapoint (e.g., an image here) by gradually adding gaussian noises and ultimately resulting in a pure Gaussian. 1. the reverse (generative) process which learn a model to approximate the reverse to gradually remove this series of noises and recover the data/image with salient features.”
- **Ho2020 p.2** (direct): “called the forward process or diffusion process, is ﬁxed to a Markov chain that gradually adds Gaussian noise to the data”
- **Ho2020 p.2** (direct): “is called the reverse process, and it is deﬁned as a Markov chain with learned Gaussian transitions”
- **WK08 p.15** (partial): “The forward process (noising)”
- **WK08 p.16** (partial): “The reverse process (sampling)”
- ⚠ look at: WK08 p.13, WK08 p.15, WK08 p.16 — WK08 p15 and p16 extract only a title (5 words each) and probably carry equations or diagrams as images; p13 is a figure. Those labels are title matches, not verified answers.
- also consider (not labelled): Ho2020 p.3, Ho2020 p.4
- note: WK08 p14 and Ho p2 define both processes in text. WK08 p15/p16 are title-only in the extracted text, so they are labelled 'partial' (title match). Ho p3 and p4 (Sections 3.1 and 3.2) discuss each process in more depth and are listed for you to decide.

## q002 [conceptual] Why is Stable Diffusion called "stable"?  ⚠ NEEDS VISUAL CHECK
status: **draft**  |  origin: readme_seed
- **WK08 p.6** (partial): “Why it is called “Stable” Diffusion?”
- **WK08 p.7** (partial): “Why it is called “Stable” Diffusion?”
- **WK08 p.8** (partial): “Why it is called “Stable” Diffusion?”
- ⚠ look at: WK08 p.6, WK08 p.7, WK08 p.8, WK08 p.26, WK08 p.27, WK08 p.28 — The answer is not in the extracted text; slides p6-p8 contain only the title and tensor shapes, the explanation is probably the diagram. A reviewer must look at the slides and decide which pages answer the question.
- also consider (not labelled): WK08 p.26, WK08 p.27, WK08 p.28
- note: The extracted text of these slides contains only the question as a title plus tensor shapes ([3,256,256], [4,64,64] ...). The explanation is evidently in the figures. Labelled 'partial' (title match) until you confirm what the slides show. Diffusion-in-latent-space slides (p26-p28) may be part of the answer.

## q003 [conceptual] Why is U-Net used in diffusion models?
status: **draft**  |  origin: readme_seed
- **WK08 p.18** (direct): “We need a function that maps: Noisy Image -> Noise Prediction [HxWxC] -> [HxWxC] Why not use a standard classifier?”
- **WK08 p.19** (direct): “We could use a stack of convolutions (FCN) Problem, we lose: ● Global context ● Fine-grained details”
- **WK08 p.20** (direct): “Downsample the image to extract semantic context Then upsample features to reconstruct spatial resolution”
- also consider (not labelled): WK08 p.17, WK08 p.21, WK08 p.22
- note: The argument spans three slides: the requirement (noisy image -> noise prediction of the same shape), why plain convolutions lose global context and detail, and the U-Net solution. p17, p21 and p22 are related and listed for you to decide.

## q004 [conceptual] What is the trade-off between network depth and contour precision in a U-Net?
status: **draft**  |  origin: drafted_from_documents
- **WK08 p.21** (direct): “Network depth: the deeper it is, the more subsampling is needed, and the network's recognition capacity increases.”
- **WK08 p.21** (direct): “Contour precision: the more subsampling takes place, the smaller the input gets, reducing the precision of the post-upsampling contours.”

## q005 [conceptual] What is the effect of skip connections in the U-Net?  ⚠ NEEDS VISUAL CHECK
status: **draft**  |  origin: drafted_from_documents
- **WK08 p.22** (partial): “The Effect of Skip Connections”
- ⚠ look at: WK08 p.22 — Slide p22 extracts only its title; the explanation is in a figure. Cannot be labelled from text.
- note: Title-only slide (5 words). The content is a figure.

## q006 [conceptual] How is time information given to the denoising U-Net in Stable Diffusion?  ⚠ NEEDS VISUAL CHECK
status: **draft**  |  origin: drafted_from_documents
- **WK08 p.25** (direct): “(time_proj): Timesteps() (time_embedding): TimestepEmbedding”
- **WK08 p.24** (partial): “Note: Add Time Dependency Conv tensor Linear/ MLP”
- ⚠ look at: WK08 p.24 — Slide p24 has only an 8-word note next to a diagram.
- note: p25 shows the model printout with a time projection and time embedding. p24 has an 8-word note that goes with a diagram. The Ho et al. equivalent is a separate question.

## q007 [numeric] What are the input and output channel counts of the first and last convolution layers in the Stable Diffusion U-Net listing?
status: **draft**  |  origin: drafted_from_documents
- **WK08 p.25** (direct): “(conv_in): Conv2d(4, 320, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))”
- **WK08 p.25** (direct): “(conv_out): Conv2d(320, 4, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))”

## q008 [definition] What does the latent state contain in latent-space diffusion?
status: **draft**  |  origin: drafted_from_documents
- **WK08 p.28** (direct): “Meaning of latent space • Latent state contains a “sketch version” of the image.”
- also consider (not labelled): WK08 p.27

## q009 [conceptual] Why are words represented as vectors instead of dictionary indices?
status: **draft**  |  origin: drafted_from_documents
- **WK08 p.30** (direct): “Unlike pixel, meaning of word are not explicitly in the characters. • Word can be represented as index in dictionary • But index is also meaningless. • Represent words in a vector space • Vector geometry => semantic relation.”
- **WK09 p.14** (direct): “Unlike pixel, meaning of word are not explicitly in the characters. ● Word can be represented as index in dictionary ○ But index is also meaningless. ● Represent words in a vector space ○ Vector geometry => semantic relation.”
- note: The same content appears in both slide decks, so both pages are labelled.

## q010 [conceptual] Why do word vectors need to depend on context?
status: **draft**  |  origin: drafted_from_documents
- **WK08 p.31** (direct): “Meaning of word depends on context, not always the same. • “I book a ticket to buy that book.” • Word vectors should depend on context. • Transformers let each word “absorb” influence from other words”
- **WK09 p.15** (direct): “Meaning of word depends on context, not always the same. “I book a ticket to buy that book.” Word vectors should depend on context. ● Transformers let each word “absorb” influence from other words”
- note: The same content appears in both slide decks, so both pages are labelled.

## q011 [conceptual] How does CLIP align text and images?
status: **draft**  |  origin: readme_seed
- **WK09 p.17** (direct): “Learn a joint encoding space for text caption and image; ● Maximize representation similarity between an image and its caption; ● Minimize other pairs.”
- **WK09 p.16** (partial): “Contrastive Learning, matching image and text. (CLIP)”
- **WK08 p.32** (partial): “Contrastive Learning, matching image and text. (CLIP)”
- also consider (not labelled): WK09 p.18, WK09 p.20

## q012 [factual] Which text encoder does Stable Diffusion use?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.21** (direct): “Encoder in Stable Diffusion: pre-trained CLIP ViT-L/14 text encoder”
- **WK09 p.24** (partial): “The latent representation of each of the words in the prompt (from the CLIP text encoder)”

## q013 [conceptual] Why is one-hot class-label conditioning limiting for image generation?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.6** (direct): “Categorical – binary choices ● No fine-grained control!”
- **WK09 p.7** (direct): “Categorical labels do not lead to smooth, continuous latent spaces of representations”
- **WK09 p.8** (partial): “Issues: ● ImageNET1k has just 1.2M images. ● Coarsely labelled, categorical”
- also consider (not labelled): WK09 p.4, WK09 p.5, WK09 p.10

## q014 [numeric] How large is LAION-5B compared with ImageNet-1k?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.9** (direct): “LAION-5B [2] is ~5000x the size of ImageNET1k(!)”

## q015 [conceptual] What two ingredients are needed to condition a diffusion model on a text prompt?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.12** (direct): “We need 2 key ingredients: 1. A way to encode representations of natural language prompts and aligning the vision and text. 2. A mechanism for fusing text representations with a Latent diffusion model (LDM)”
- **WK09 p.24** (direct): “We now have our two key ingredients: 1. The latent representation of the image, at all spatial positions (from the U-Net denoiser) 2. The latent representation of each of the words in the prompt (from the CLIP text encoder)”

## q016 [definition] What is cross-attention in latent diffusion models?  ⚠ NEEDS VISUAL CHECK
status: **draft**  |  origin: readme_seed
- **WK09 p.24** (direct): “How are these representations from the multiple modalities combined? In LDMs, this is done through the so-called cross-attention mechanism.”
- **WK09 p.26** (direct): “Cross-attention in a multimodal context models instead the interactions between the “tokens” of two modalities (e.g. pixels and words).”
- **WK09 p.27** (direct): “Key idea of cross attention: Let the image patches attend to words in a prompt!”
- **WK09 p.28** (partial): “Intuition: not all patches of the image are equally relevant to each word in the prompt”
- ⚠ look at: WK09 p.29, WK09 p.30, WK09 p.31 — Slides p29-p31 are titled 'Self-attention mechanism' / 'Cross-attention mechanism' and extract only 2-16 words; they probably show the mechanism as a diagram or equations that could be relevant.
- also consider (not labelled): WK09 p.29, WK09 p.30, WK09 p.31

## q017 [comparison] How does self-attention differ from cross-attention?  ⚠ NEEDS VISUAL CHECK
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.26** (direct): “Each patch in the transformer attends to all patches in an image. ● Captures spatial correlations and relationships between different patches, within an image.”
- **WK09 p.26** (direct): “Cross-attention in a multimodal context models instead the interactions between the “tokens” of two modalities (e.g. pixels and words).”
- **WK09 p.25** (partial): “We are going to compare and contrast multi-modal cross-attention with self-attention like the kind we have seen in ViTs from Weeks 3&4, in two ways: 1. First, the conceptual differences at a high-level. 2. Secondly, the mathematical differences at a low-level.”
- ⚠ look at: WK09 p.29, WK09 p.30 — The 'mathematical differences' promised on p25 are probably on the figure slides p29 ('Self-attention mechanism') and p30 ('Cross-attention mechanism'), which extract 3 and 2 words.
- note: p25 announces a conceptual comparison (p26) and a mathematical comparison (probably p29/p30, which are figure slides).

## q018 [conceptual] How can cross-attention maps be used to interpret Stable Diffusion?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.32** (direct): “The attention maps M also provide a text-pixel attribution: interpretation of how SD is combining each word to form a coherent image.”
- also consider (not labelled): WK09 p.31

## q019 [conceptual] How can attention maps be used to edit generated images?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.33** (direct): “One can even selectively edit the attention maps to locally edit only single words – preserving the rest of the image!”

## q020 [conceptual] Why do traditional diffusion models need about 1000 inference steps?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.36** (direct): “Traditional Diffusion follows curved paths. We must take small steps to stay on the path. This leads to ~1000 inference steps!”
- **Ho2020 p.5** (partial): “We set T = 1000 for all experiments so that the number of neural network evaluations needed during sampling matches previous work [53, 55].”
- note: Ho p5 explains the choice of T = 1000 sampling steps, which is related but not the curved-path argument.

## q021 [definition] What does flow matching learn?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.37** (direct): “Flow Matching (FM) learns a Vector Field to push a probability distribution from t=0 (noise) to t=1 (data) Unlike Diffusion, FM can model any smooth path between two distributions”

## q022 [conceptual] How is diffusion related to flow matching?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.38** (direct): “Diffusion is just a special case of Flow Matching”
- **WK09 p.37** (partial): “Unlike Diffusion, FM can model any smooth path between two distributions”

## q023 [conceptual] Why did the learned flow trajectories stay curved even though the velocity field was trained to match straight lines?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.42** (direct): “Even though we trained our velocity field to match straight lines, the model learned curved trajectories Why? - Independent Coupling”

## q024 [conceptual] How does rectified flow straighten the paths?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.43** (direct): “We can recursively generate data (X0, X1) from a trained flow and use it to retrain a model to uncross the paths, rectifying the flow”
- **WK09 p.42** (partial): “How can we learn straighter trajectories?”

## q025 [factual] What is the most efficient way to move mass according to optimal transport?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.39** (direct): “Optimal Transport: The most efficient way to move mass is a straight line”

## q026 [factual] Is the diffusion model in Ho et al. a conditional or an unconditional model?
status: **draft**  |  origin: drafted_from_documents
- **WK09 p.3** (direct): “The diffusion model in the CW2 of Ho et al. [1] are unconditional models. Unconditional diffusion model: p(x)”
- **Ho2020 p.5** (partial): “With our FID score of 3.17, our unconditional model achieves better sample quality than most models in the literature, including class conditional models.”

## q027 [definition] What simplified training objective do Ho et al. use?
status: **draft**  |  origin: readme_seed
- **Ho2020 p.5** (direct): “we found it beneﬁcial to sample quality (and simpler to implement) to train on the following variant of the variational bound:”
- **Ho2020 p.5** (direct): “Since our simpliﬁed objective (14) discards the weighting in Eq. (12), it is a weighted variational bound that emphasizes different aspects of reconstruction compared to the standard variational bound”
- **Ho2020 p.4** (partial): “3.4 Simpliﬁed training objective With the reverse process and decoder deﬁned above, the variational bound, consisting of terms derived from Eqs. (12) and (13), is clearly differentiable with respect toθ and is ready to be employed for”
- note: Eq. (14) itself is on p5 but its extracted text is garbled math, so the quotes are the surrounding prose.

## q028 [numeric] What FID and Inception score does the model achieve on unconditional CIFAR10?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.1** (direct): “On the unconditional CIFAR10 dataset, we obtain an Inception score of 9.46 and a state-of-the-art FID score of 3.17.”
- **Ho2020 p.5** (direct): “Ours (Lsimple) 9.46±0.11 3.17 ≤ 3.75 (3.72)”
- **Ho2020 p.5** (direct): “With our FID score of 3.17, our unconditional model achieves better sample quality than most models in the literature, including class conditional models.”

## q029 [numeric] How many diffusion timesteps T and which forward-process variance schedule are used?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.5** (direct): “We set T = 1000 for all experiments so that the number of neural network evaluations needed during sampling matches previous work [53, 55].”
- **Ho2020 p.5** (direct): “We set the forward process variances to constants increasing linearly from β1 = 10−4 to βT = 0.02.”
- **Ho2020 p.14** (direct): “We set T = 1000 without a sweep, and we chose a linear schedule fromβ1 = 10−4 toβT = 0.02.”
- also consider (not labelled): Ho2020 p.8
- note: Stated in the main text (p5) and again in the appendix (p14). p8 mentions T = 1000 in passing (diffusion length vs data dimension).

## q030 [factual] What network architecture is used for the reverse process in Ho et al.?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.5** (direct): “To represent the reverse process, we use a U-Net backbone similar to an unmasked PixelCNN++ [52, 48] with group normalization throughout [66].”
- **Ho2020 p.14** (direct): “Our neural network architecture follows the backbone of PixelCNN++ [52], which is a U-Net [48] based on a Wide ResNet [72]. We replaced weight normalization [49] with group normalization [66] to make the implementation simpler.”
- **Ho2020 p.5** (partial): “We use self-attention at the 16× 16 feature map resolution”

## q031 [factual] How is the diffusion timestep t provided to the network in Ho et al.?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.5** (direct): “Parameters are shared across time, which is speciﬁed to the network using the Transformer sinusoidal position embedding”
- **Ho2020 p.14** (direct): “Diffusion timet is speciﬁed by adding the Transformer sinusoidal position embedding [60] into each residual block.”
- **Ho2020 p.15** (direct): “We condition all layers ont by adding in the Transformer sinusoidal position embedding”

## q032 [conceptual] What parameterization of the reverse process mean do Ho et al. propose?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.4** (direct): “We have shown that the ϵ-prediction parameterization both resembles Langevin dynamics and simpliﬁes the diffusion model’s variational bound to an objective that resembles denoising score matching.”
- **Ho2020 p.4** (direct): “To summarize, we can train the reverse process mean function approximator µθ to predict ˜µt, or by modifying its parameterization, we can train it to predict”
- **Ho2020 p.6** (partial): “performs approximately as well as predicting ˜µ when trained on the variational bound with ﬁxed variances, but much better when trained with our simpliﬁed objective.”
- note: The mean is parameterised through an epsilon (noise) prediction network; the quotes avoid math symbols because they extract poorly.

## q033 [comparison] In the ablation, how does predicting epsilon compare with predicting the posterior mean?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.6** (direct): “performs approximately as well as predicting ˜µ when trained on the variational bound with ﬁxed variances, but much better when trained with our simpliﬁed objective.”
- **Ho2020 p.5** (direct): “Table 2: Unconditional CIFAR10 reverse process parameterization and training objec- tive ablation.”
- note: The numbers are in Table 2 on p5; the interpretation is in Section 4.2 on p6.

## q034 [conceptual] Why do Ho et al. keep the reverse process variances fixed instead of learning them?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.6** (direct): “We also see that learning reverse process variances (by incorporating a parameterized diagonal Σθ(xt) into the variational bound) leads to unstable training and poorer sample quality compared to ﬁxed variances.”
- **Ho2020 p.3** (partial): “First, we set Σθ(xt,t ) =σ2 t I to untrained time dependent constants.”

## q035 [conceptual] How can x_t be sampled directly from x_0 in the forward process?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.2** (direct): “A notable property of the forward process is that it admits sampling xt at an arbitrary timestept in closed form”
- note: The closed-form expression is Eq. (4) on p2; the quote is the sentence introducing it.

## q036 [conceptual] Why does the simplified objective down-weight loss terms at small t?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.5** (direct): “In particular, our diffusion process setup in Section 4 causes the simpliﬁed objective to down-weight loss terms corresponding to smallt. These terms train the network to denoise data with very small amounts of noise, so it is beneﬁcial to down-weight them so that the network can focus on more difﬁcult denoising tasks at larger t terms.”

## q037 [factual] Do the diffusion models in Ho et al. achieve competitive log likelihoods?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.2** (direct): “Despite their sample quality, our models do not have competitive log likelihoods compared to other likelihood-based models”
- **Ho2020 p.6** (direct): “they are not competitive with other types of likelihood-based generative models [7].”

## q038 [conceptual] What do Ho et al. conclude about diffusion models as lossy compressors?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.6** (direct): “Since our samples are nonetheless of high quality, we conclude that diffusion models have an inductive bias that makes them excellent lossy compressors.”
- also consider (not labelled): Ho2020 p.7, Ho2020 p.13

## q039 [conceptual] How can the Gaussian diffusion model be interpreted as an autoregressive model?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.8** (direct): “We can therefore interpret the Gaussian diffusion model (2) as a kind of autoregressive model with a generalized bit ordering that cannot be expressed by reordering data coordinates.”
- **Ho2020 p.7** (partial): “Connection to autoregressive decoding Note that the variational bound (5) can be rewritten as:”
- **Ho2020 p.2** (partial): “the sampling procedure of diffusion models is a type of progressive decoding that resembles autoregressive decoding along a bit ordering that vastly generalizes what is normally possible with autoregressive models.”
- **Ho2020 p.1** (partial): “can be interpreted as a generalization of autoregressive decoding”
- note: p8 is the full argument. p1 (abstract) and p2 (introduction) state the conclusion in one sentence, so they are 'partial'.

## q040 [factual] Which attributes vary smoothly in the CelebA-HQ latent-space interpolations?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.8** (direct): “The reverse process produces high-quality reconstructions, and plausible interpolations that smoothly vary attributes such as pose, skin tone, hairstyle, expression and background, but not eyewear.”

## q041 [conceptual] What happens to interpolations when more diffusion steps are applied before mixing the latents?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.8** (direct): “Larger t results in coarser and more varied interpolations, with novel samples att = 1000 (Appendix Fig. 9).”
- **Ho2020 p.15** (direct): “Coarse-to-ﬁne interpolation Figure 9 shows interpolations between a pair of source CelebA 256× 256 images as we vary the number of diffusion steps prior to latent space interpolation. Increasing the number of diffusion steps destroys more structure in the source images”
- **Ho2020 p.16** (direct): “In the limiting case of 0 diffusion steps, the interpolation mixes source images in pixel space. On the other hand, after 1000 diffusion steps, source information is lost and interpolations are novel samples.”
- note: The appendix paragraph starts at the bottom of p15 and continues at the top of p16, so both pages are labelled (a page-level limitation: the answer straddles a page break).

## q042 [numeric] How many parameters do the CIFAR10 and the LSUN/CelebA-HQ models have?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.14** (direct): “Our CIFAR10 model has 35.7 million parameters, and our LSUN and CelebA-HQ models have 114 million parameters.”

## q043 [numeric] What dropout rate is used on CIFAR10 and why?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.14** (direct): “We set the dropout rate on CIFAR10 to0.1 by sweeping over the values{0.1, 0.2, 0.3, 0.4}. Without dropout on CIFAR10, we obtained poorer samples reminiscent of the overﬁtting artifacts in an unregularized PixelCNN++ [52].”

## q044 [numeric] What EMA decay factor is used for the model parameters?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.15** (direct): “We used EMA on model parameters with a decay factor of 0.9999.”

## q045 [comparison] How does the model in Ho et al. differ from NCSN?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.15** (direct): “We use a U-Net with self-attention; NCSN uses a ReﬁneNet with dilated convolutions.”
- **Ho2020 p.15** (direct): “Diffusion models scale down the data with each forward process step (by a√1−βt factor) so that variance does not grow when adding noise, thus providing consistently scaled inputs to the neural net reverse process. NCSN omits this scaling factor.”
- note: Appendix C lists four differences; the two quotes are the first two.

## q046 [numeric] What FID does the larger LSUN Bedroom model achieve?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.13** (direct): “Ours (Lsimple, large) 4.90”
- **Ho2020 p.23** (direct): “Figure 17: LSUN Bedroom generated samples, large model. FID=4.90”
- **Ho2020 p.6** (partial): “Figure 4: LSUN Bedroom samples. FID=4.90”
- note: p6 Figure 4 gives the same FID but the caption does not say 'large'; labelled partial.

## q047 [factual] What are the steps of the DDPM training and sampling algorithms?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.4** (direct): “Algorithm 1 Training 1: repeat 2: x0∼q(x0) 3: t∼ Uniform({1,...,T }) 4: ϵ∼N (0, I) 5: Take gradient descent step on ∇θ ‖‖ϵ− ϵθ(√¯αtx0 +√1− ¯αtϵ,t ) ‖‖2 6: until converged Algorithm 2 Sampling 1: xT∼N (0, I) 2: fort =T,..., 1 do 3: z∼N (0, I) ift> 1, else z = 0 4: xt−1 = 1√αt ( xt− 1−αt√1−¯αt ϵθ(xt,t ) ) +σtz 5: end for 6: return x0”
- note: Both algorithms are on p4; the extracted text keeps the step numbering but the equations are garbled.

## q048 [conceptual] How are diffusion models connected to denoising score matching and Langevin dynamics?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.4** (direct): “optimizing an objective resembling denoising score matching is equivalent to using variational inference to ﬁt the ﬁnite-time marginal of a sampling chain resembling Langevin dynamics.”
- **Ho2020 p.2** (direct): “In addition, we show that a certain parameterization of diffusion models reveals an equivalence with denoising score matching over multiple noise levels during training and with annealed Langevin dynamics during sampling”
- **Ho2020 p.8** (direct): “establishes a connection between diffusion models and denoising score matching over multiple noise levels with annealed Langevin dynamics for sampling”
- **Ho2020 p.1** (direct): “a novel connection between diffusion probabilistic models and denoising score matching with Langevin dynamics”
- **Ho2020 p.3** (direct): “we establish a new explicit connection between diffusion models and denoising score matching (Section 3.2)”
- **Ho2020 p.9** (partial): “we have found connections among diffusion models and variational inference for training Markov chains, denoising score matching and annealed Langevin dynamics”
- also consider (not labelled): Ho2020 p.15
- note: The connection is stated in the abstract (p1), introduction (p2), Section 3 (p3-p4), related work (p8) and conclusion (p9). p15 (appendix C) compares the Langevin-like sampler with NCSN.

## q049 [conceptual] What broader-impact concerns do Ho et al. raise?
status: **draft**  |  origin: drafted_from_documents
- **Ho2020 p.9** (direct): “Unfortunately, there are numerous well-known malicious uses of generative models. Sample gen- eration techniques can be employed to produce fake images and videos of high proﬁle ﬁgures for political purposes.”
- **Ho2020 p.9** (direct): “Generative models also reﬂect the biases in the datasets on which they are trained. As many large datasets are collected from the internet by automated systems, it can be difﬁcult to remove these biases, especially when the images are unlabeled.”

## q050 [not-covered] What is classifier-free guidance and how is the guidance scale chosen?  ⚠ NEEDS VISUAL CHECK
status: **draft**  |  origin: drafted_from_documents
- expected: NOT covered by the documents (no relevant page)
- ⚠ look at: WK08 p.11, WK08 p.12 — Absence claim based on the extracted text only. Keyword search found no match in any PDF, but WK08 p11-p12 have no extractable text and many slides are figures, so a human should confirm that no slide covers the topic.
- note: Searched 'classifier-free', 'classifier free', 'guidance': no match in any PDF.

## q051 [not-covered] How does DDIM sampling reduce the number of sampling steps?  ⚠ NEEDS VISUAL CHECK
status: **draft**  |  origin: drafted_from_documents
- expected: NOT covered by the documents (no relevant page)
- ⚠ look at: WK08 p.11, WK08 p.12 — Absence claim based on the extracted text only. Keyword search found no match in any PDF, but WK08 p11-p12 have no extractable text and many slides are figures, so a human should confirm that no slide covers the topic.
- note: Searched 'DDIM': no match in any PDF.

## q052 [not-covered] How does ControlNet add spatial conditioning to Stable Diffusion?  ⚠ NEEDS VISUAL CHECK
status: **draft**  |  origin: drafted_from_documents
- expected: NOT covered by the documents (no relevant page)
- ⚠ look at: WK08 p.11, WK08 p.12 — Absence claim based on the extracted text only. Keyword search found no match in any PDF, but WK08 p11-p12 have no extractable text and many slides are figures, so a human should confirm that no slide covers the topic.
- note: Searched 'ControlNet': no match in any PDF.

## q053 [not-covered] What KL regularisation weight is used when training the Stable Diffusion autoencoder?  ⚠ NEEDS VISUAL CHECK
status: **draft**  |  origin: drafted_from_documents
- expected: NOT covered by the documents (no relevant page)
- ⚠ look at: WK08 p.11, WK08 p.12 — Absence claim based on the extracted text only. Keyword search found no match in any PDF, but WK08 p11-p12 have no extractable text and many slides are figures, so a human should confirm that no slide covers the topic.
- note: Searched 'KL regulari', 'KL weight', 'VAE' (only a figure caption on WK08 p10 and the Ho abstract mention VAEs).

