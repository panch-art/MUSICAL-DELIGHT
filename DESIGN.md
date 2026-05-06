---
name: Sonic Fluidity
colors:
  surface: '#00101c'
  surface-dim: '#00101c'
  surface-bright: '#002f49'
  surface-container-lowest: '#000000'
  surface-container-low: '#001524'
  surface-container: '#001c2d'
  surface-container-high: '#002236'
  surface-container-highest: '#00283f'
  on-surface: '#d0e8ff'
  on-surface-variant: '#35b4ff'
  inverse-surface: '#f6f9ff'
  inverse-on-surface: '#005a86'
  outline: '#007cb6'
  outline-variant: '#004c72'
  surface-tint: '#6ed3f8'
  primary: '#6ed3f8'
  on-primary: '#004659'
  primary-container: '#0d8fb2'
  on-primary-container: '#000000'
  inverse-primary: '#006782'
  secondary: '#71d3f6'
  on-secondary: '#004659'
  secondary-container: '#004152'
  on-secondary-container: '#69ccee'
  tertiary: '#99b0ff'
  on-tertiary: '#002b7e'
  tertiary-container: '#84a2ff'
  on-tertiary-container: '#002266'
  error: '#f97386'
  on-error: '#490013'
  error-container: '#871c34'
  on-error-container: '#ff97a3'
  primary-fixed: '#74d9fe'
  primary-fixed-dim: '#65cbf0'
  on-primary-fixed: '#003544'
  on-primary-fixed-variant: '#00546a'
  secondary-fixed: '#b8eaff'
  secondary-fixed-dim: '#8de0ff'
  on-secondary-fixed: '#004557'
  on-secondary-fixed-variant: '#00647c'
  tertiary-fixed: '#84a2ff'
  tertiary-fixed-dim: '#7795f0'
  on-tertiary-fixed: '#00051c'
  on-tertiary-fixed-variant: '#002a7a'
  primary-dim: '#5fc5ea'
  secondary-dim: '#62c5e7'
  tertiary-dim: '#7c9af6'
  error-dim: '#c44b5f'
  background: '#00101c'
  on-background: '#d0e8ff'
  surface-variant: '#00283f'
typography:
  headline-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  input-text:
    fontFamily: Plus Jakarta Sans
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.5px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 4px
  margin-edge: 16px
  gutter-message: 8px
  stack-padding: 12px
---

## Brand & Style

This design system is built for a mobile-first AI experience that feels both intelligent and rhythmically inspired. The aesthetic bridges the gap between high-utility productivity tools and expressive entertainment platforms. 

The visual style is **Minimalist-Modern** with subtle **Glassmorphic** accents, now optimized for a high-performance **Dark Mode** environment. It prioritizes content clarity while using depth and vibrant accents to create a layered, tactile experience. The atmosphere feels like a sophisticated digital cockpit—cool, focused, and responsive, evoking a sense of technical precision and calm.

## Colors

The palette has transitioned to a deep, tech-forward **Dark Mode** centered around **Electric Cyan** and **Deep Azure**. The interface uses dark, tinted neutrals to maintain depth without the harshness of pure black, ensuring comfort during extended night-time usage.

- **Primary (#40abcf):** A vibrant cyan used for user message bubbles, active states, and high-priority actions.
- **Secondary (#2998b9):** A muted teal-blue used for supporting UI elements and inactive states.
- **Tertiary (#405fb7):** A deep royal blue reserved for accents and highlighting metadata.
- **Neutral (#1588c5):** The foundation for surface tones, creating a cohesive, blue-tinted dark environment.

## Typography

This design system utilizes **Plus Jakarta Sans** to achieve the clean, systematic feel of SF Pro and Roboto while adding a touch of contemporary warmth. 

The hierarchy is strictly functional:
- **Body Text (14px):** Optimized for long-form AI responses and message history readability against dark backgrounds.
- **Input Text (16px):** Sized specifically to prevent iOS browser auto-zoom and ensure comfortable typing.
- **Headlines:** Reserved for the header and song titles within cards, utilizing a semi-bold weight for immediate recognition.

## Layout & Spacing

This design system employs a **Fluid Mobile Grid** based on an **8px rhythm**. The layout is optimized for single-handed use, with interactive elements placed within easy reach of the thumb.

- **Margins:** A standard 16px horizontal margin ensures content does not touch the device edges.
- **Message Spacing:** 8px vertical spacing between bubbles from the same sender; 16px between different senders.
- **Safe Areas:** The design strictly respects top and bottom system safe areas, ensuring the floating input bar remains visible and accessible.

## Elevation & Depth

Visual hierarchy is conveyed through **Tonal Layering** and **Luminous Accents** suitable for dark mode.

- **Level 0 (Background):** The deepest neutral blue shade (#111416).
- **Level 1 (Message Bubbles & Chips):** AI bubbles use slightly lighter surface tones or subtle 1px outlines to distinguish them from the background.
- **Level 2 (Floating Input Bar):** The bottom bar uses a higher elevation with a backdrop blur (Glassmorphism) to indicate it sits above the scrolling content.
- **Deference:** Contrast is created by increasing the brightness of blue-tinted surfaces as they "rise" toward the user.

## Shapes

The shape language is organic and approachable. Message bubbles use a asymmetrical rounding logic:
- **User Bubbles:** High roundedness on all corners except the bottom right.
- **AI Bubbles:** High roundedness on all corners except the bottom left.
- **Chips & Inputs:** Fully pill-shaped (rounded-full) to distinguish them as actionable, interactive components separate from the conversational flow.

## Components

### Message Bubbles
- **User:** Primary Cyan background, dark text. Aligned to the right.
- **AI:** Surface-container (dark blue) background, off-white text. Aligned to the left. Elevation Level 1.

### Example Question Chips
- Horizontal scrolling list of chips located just above the input bar.
- Semi-transparent dark background with a 1px Primary Cyan border. 
- Compact typography (Label-sm) for quick scanning.

### Fixed Header
- Transparent with a heavy background blur.
- Minimalist center-aligned title with a subtle glow "Active" status indicator.
- Contains thin-line icons for settings or history.

### Floating Bottom Input Bar
- A rounded container that appears to float above the chat.
- Contains a 16px text field and a circular "Send" button using the Primary Cyan color.
- Includes a subtle "+" icon for attaching media or music-specific tools.

### Music Playback Cards
- Inline cards within the chat for song previews.
- Uses a darker "Secondary" or surface-container background to differentiate from message bubbles.
- Features prominent "Play" icons and high-quality album art with 8px corner radii.